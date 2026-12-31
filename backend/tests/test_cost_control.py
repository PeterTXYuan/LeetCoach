"""Offline admission and metering tests using independent connections to real SQLite."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from pathlib import Path
import tempfile
from threading import Barrier, Event
import unittest
from unittest.mock import patch

from fastapi import HTTPException, Request

from db_test_support import BACKEND_DIR
from app.beta import TrafficGuard
from app.runtime import BetaSettings
from app.cost_control import DAY, Ledger, Limits, initialize, transaction
from app.llm.starter_diagnostics import observe


class CostControlTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db = Path(tmp.name) / "usage.db"
        initialize(self.db)
        self.now = 20 * DAY + 100
        self.config = Limits(db=self.db, max_input=500, input_price=330000, output_price=710000,
                             daily_tokens=100000, daily_micros=100000, client_tokens=80000,
                             client_micros=80000, rpm=100, client_rpm=50, hints=20, linked=10, concurrency=2)

    def ledger(self, **changes):
        return Ledger(replace(self.config, **changes), lambda: self.now)

    def denied(self, reason, operation):
        with self.assertRaises(HTTPException) as caught:
            operation()
        error = caught.exception
        self.assertEqual(error.detail["reason"], reason)
        self.assertIn(error.status_code, (429, 503))
        self.assertGreater(int(error.headers["Retry-After"]), 0)
        return int(error.headers["Retry-After"])

    def rows(self):
        with transaction(self.db) as db:
            return db.execute("SELECT tokens, micros, pending FROM attempts ORDER BY id").fetchall()

    def test_address_trust_ipv6_rotation_and_separate_read_buckets(self):
        settings = BetaSettings(self.db, "", "", "off", trusted_proxy="127.0.0.1")
        clock = patch("app.beta.monotonic", return_value=100)
        clock.start()
        self.addCleanup(clock.stop)
        guard = TrafficGuard()

        def request(peer, headers, path="/api/problems/two-sum/hints"):
            return Request(dict(type="http", client=(peer, 5000), headers=headers, method="GET",
                                path=path, server=("example.test", 443), scheme="https"))

        forwarded = [(b"x-real-ip", b"2001:db8::7")]
        direct = request("192.0.2.2", forwarded)
        self.assertIsNone(guard.check(direct, settings))
        self.assertEqual(direct.state.network, "192.0.2.2")
        self.assertEqual(guard.check(request("127.0.0.1", []), settings).status_code, 403)
        self.assertEqual(guard.check(request("127.0.0.1", forwarded * 2), settings).status_code, 403)
        for _ in range(120):
            proxied = request("127.0.0.1", forwarded)
            self.assertIsNone(guard.check(proxied, settings))
            self.assertEqual(proxied.state.network, "2001:db8::")
        rotated = [(b"x-real-ip", b"2001:db8::8")]
        self.assertEqual(guard.check(request("127.0.0.1", rotated), settings).status_code, 429)
        self.assertIsNone(guard.check(request("127.0.0.1", rotated, "/api/problems/two-sum"), settings))

    def test_read_only_quota_recovers_on_settlement_and_checks_both_clients(self):
        ledger = self.ledger(daily_tokens=11000, hints=1)
        ticket = ledger.reserve("a", "x", "one", "hint")
        self.denied("AI_DAILY_BUDGET", lambda: ledger.reserve("b", "y", "two", "linked"))
        self.assertEqual(ledger.availability("b", "y"), {"hint": True, "linked": False})
        ledger.settle(ticket, {"promptTokens": 50, "completionTokens": 50, "totalTokens": 100}, False)
        before = self.db.read_bytes()
        self.now += 1
        self.assertEqual(ledger.availability("b", "y"), {"hint": True, "linked": True})
        for network, install in (("a", None), ("b", "x")):
            self.assertEqual(ledger.availability(network, install), {"hint": False, "linked": True})
        self.assertEqual(self.db.read_bytes(), before)
        # Positive status neither reserves capacity nor overrides a later denial.
        ledger.reserve("b", "y", "two", "linked")
        self.denied("AI_DAILY_BUDGET", lambda: ledger.reserve("c", "z", "three", "linked"))

    def test_simultaneous_budget_race_across_independent_workers(self):
        start = Barrier(12)
        calls = []

        def worker(n):
            ledger = self.ledger(daily_tokens=2000)
            start.wait()
            try:
                ledger.run(str(n), str(n), str(n), "hint", lambda _limit: calls.append(n))
                return 200
            except HTTPException as exc:
                return exc.status_code

        with ThreadPoolExecutor(12) as pool:
            results = list(pool.map(worker, range(12)))
        self.assertEqual(results.count(200), 1)
        self.assertEqual(len(calls), 1)
        self.assertEqual(self.rows(), [(2000, 1230, 0)])

    def test_duplicate_network_install_and_global_inflight_limits(self):
        waiting, release = Event(), Event()

        def hold(_limit):
            waiting.set()
            return release.wait(timeout=5)

        with ThreadPoolExecutor(1) as pool:
            future = pool.submit(self.ledger().run, "a", "x", "one", "hint", hold)
            try:
                self.assertTrue(waiting.wait(timeout=3))
                for peer, install, key in (("a", "y", "two"), ("b", "x", "two"), ("b", "y", "one")):
                    reason = "AI_IN_FLIGHT" if key == "one" else "AI_BUSY"
                    self.denied(reason, lambda: self.ledger().reserve(peer, install, key, "hint"))
                second = self.ledger().reserve("b", None, "two", "hint")
                self.denied("AI_BUSY", lambda: self.ledger().reserve("c", None, "three", "hint"))
                self.ledger().settle(second, {}, False)
            finally:
                release.set()
            self.assertTrue(future.result())
        self.assertEqual(len(self.rows()), 2)

    def test_actual_usage_rounds_up_missing_and_invalid_usage_keep_maximum(self):
        def measured(_limit):
            observe({"kind": "hint_usage", "promptTokens": 11, "completionTokens": 1, "totalTokens": 12})
            raise ValueError("invalid response after billing")

        with self.assertRaises(ValueError):
            self.ledger().run("a", None, "one", "hint", measured)
        for invalid in ({}, {"promptTokens": -2, "completionTokens": 10, "totalTokens": 8},
                        {"promptTokens": 5, "completionTokens": 10, "totalTokens": 2}):
            self.ledger().settle(self.ledger().reserve("a", None, "one", "hint"), invalid, False)
        self.assertEqual(self.rows(), [(12, 5, 0)] + [(2000, 1230, 0)] * 3)
        with transaction(self.db) as db:
            self.assertEqual(db.execute("SELECT max(length(request_key)) FROM attempts").fetchone(), (0,))

    def test_independent_daily_money_and_token_caps_reset_at_utc_midnight(self):
        for field, cap in (("daily_micros", 1230), ("daily_tokens", 2000),
                           ("client_micros", 1230), ("client_tokens", 2000)):
            with self.subTest(field=field):
                limits = {field: cap}
                self.ledger(**limits).run("a", "x", "one", "hint", lambda _limit: None)
                peer = "b" if field.startswith("daily") else "a"
                delay = self.denied("AI_DAILY_BUDGET",
                                    lambda: self.ledger(**limits).reserve(peer, "y", "two", "hint"))
                self.assertEqual(delay, DAY - self.now % DAY)
                self.now += delay
        self.assertLessEqual(len(self.rows()), 2)

    def test_rolling_rate_limits_and_durable_circuit_breaker(self):
        for i in range(3):
            self.ledger().settle(self.ledger().reserve("a", None, "one", "hint"), {}, True)
        self.denied("AI_COOLDOWN", lambda: self.ledger().reserve("b", None, "two", "linked"))
        self.now += 60
        self.ledger().run("a", "x", "one", "hint", lambda _limit: None)
        self.now += 35
        for config, peer in (({"client_rpm": 1}, "a"), ({"rpm": 1}, "b")):
            delay = self.denied("AI_RATE_LIMIT", lambda: self.ledger(**config).reserve(peer, None, "k", "hint"))
            self.assertEqual(delay, 25)
        self.now += 25
        self.ledger(rpm=1).run("a", None, "k", "hint", lambda _limit: None)

    def test_crash_keeps_reserve_and_slot_until_operator_recovers(self):
        self.ledger().reserve("address", "install-id-private", "secret-slug", "linked")
        self.now += 3600
        self.denied("AI_BUSY", lambda: self.ledger(concurrency=1).reserve("other", None, "k", "hint"))
        self.assertEqual(self.rows(), [(10500, 7265, 1)])
        for raw in (b"address", b"install-id-private", b"secret-slug"):
            self.assertNotIn(raw, self.db.read_bytes())

    def test_storage_failure_and_out_of_contract_usage_stop_billing(self):
        with self.assertRaises(FileExistsError):
            initialize(self.db)
        ticket = self.ledger().reserve("a", None, "one", "hint")
        self.ledger().settle(ticket, dict(promptTokens=501, completionTokens=1, totalTokens=502), False)
        self.denied("AI_PAUSED", lambda: self.ledger().reserve("b", None, "two", "hint"))
        with transaction(self.db):
            self.denied("AI_METER_UNAVAILABLE", lambda: self.ledger().run("a", None, "x", "hint", self.fail))
        self.db.unlink()
        self.denied("AI_METER_UNAVAILABLE", lambda: self.ledger().run("a", None, "x", "hint", self.fail))
        self.assertFalse(self.db.exists())
