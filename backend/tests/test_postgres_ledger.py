"""Opt-in integration suite. Creates its own isolated PostgreSQL cluster with TCP disabled."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from importlib.util import find_spec
import os
import getpass
import sqlite3
from pathlib import Path
import shutil
import subprocess
import tempfile
from threading import Barrier
import unittest
from unittest.mock import patch

from fastapi import HTTPException
from db_test_support import BACKEND_DIR
from app.cost_control import Limits


@unittest.skipUnless(find_spec("psycopg"), "requires PostgreSQL driver")
class OperatorTests(unittest.TestCase):
    def test_system_bundle_and_mandatory_tls_options(self):
        from app import postgres_ledger as pg

        with patch.object(pg.ssl, "get_default_verify_paths") as paths, patch.object(pg.psycopg, "connect") as driver:
            for available, expected in (("/etc/ssl/certs/ca-certificates.crt", "/etc/ssl/certs/ca-certificates.crt"),
                                        (None, "system")):
                paths.return_value.cafile = available
                pg.connect("sslmode=require channel_binding=prefer")
                self.assertEqual(driver.call_args.kwargs["sslmode"], "verify-full")
                self.assertEqual(driver.call_args.kwargs["sslrootcert"], expected)
                self.assertEqual(driver.call_args.kwargs["channel_binding"], "require")

    def test_diagnostics_never_include_raw_driver_errors(self):
        from deploy import neon_setup
        import psycopg

        for detail, category in (("certificate verify failed", "TLS trust verification failed"),
                                 ("password authentication failed", "Authentication failed"),
                                 ("timeout expired", "Connection timed out"),
                                 ("unclassified", "Database connection error")):
            exc = psycopg.OperationalError(f"private-host private-value {detail}")
            self.assertEqual(neon_setup.failure_reason(exc), category)


@unittest.skipUnless(os.environ.get("LEETCOACH_TEST_POSTGRES") == "1" and find_spec("psycopg")
                     and shutil.which("initdb") and shutil.which("pg_ctl"), "requires opt-in local PostgreSQL tools")
class PostgresTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from app import postgres_ledger as pg
        import psycopg
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        directory = Path(tmp.name) / "cluster"
        subprocess.run(["initdb", "-D", directory, "--locale=C", "-E", "UTF8", "-A", "trust"],
                       check=True, stdout=subprocess.DEVNULL)
        ctl = ["pg_ctl", "-D", directory, "-w"]
        subprocess.run(ctl + ["-l", str(directory / "test.log"), "-o",
                              f"-k {tmp.name} -c listen_addresses='' -c unix_socket_permissions=0700", "start"],
                       check=True)
        cls.addClassCleanup(subprocess.run, ctl + ["-m", "fast", "stop"], check=True)
        cls.pg = pg
        def local(_):
            return psycopg.connect(host=tmp.name, dbname="postgres", port=5432, user=getpass.getuser())
        mock = patch.object(pg, "connect", local)
        mock.start()
        cls.addClassCleanup(mock.stop)
        with pg.connect("") as db:
            cls.pin = pg.initialize(db)

    def setUp(self):
        with self.pg.connect("") as db:
            db.execute("TRUNCATE leetcoach.attempts")
            db.execute("UPDATE leetcoach.control SET failures=0, paused=0, retry_at=0, last_seen=0")
        self.limits = Limits(None, 8000, 330000, 710000, 150000, 100000, 30000,
                             20000, 3, 1, 4, 2, 1, 60)

    def ledger(self, **changes):
        return self.pg.PostgresLedger(replace(self.limits, **changes), "unused", self.pin)

    def test_alpha_setup_on_dedicated_database(self):
        from deploy import neon_setup
        import psycopg

        with self.pg.connect("") as admin:
            if admin.info.server_version // 10000 != 18:
                self.skipTest("Alpha targets PostgreSQL 18")
            socket = admin.info.host
            admin.autocommit = True
            admin.execute("CREATE ROLE test_owner LOGIN CREATEROLE")
            admin.execute("CREATE DATABASE test_quota OWNER test_owner")

        def local(role):
            return psycopg.connect(host=socket, dbname="test_quota", user=role, port=5432)

        with local("test_owner") as owner:
            owner.execute("SET TRANSACTION READ ONLY")
            neon_setup.preflight(owner, report=True)
        with self.assertRaises(SystemExit), local("test_owner") as owner:
            owner.execute("CREATE SCHEMA leetcoach")
            neon_setup.preflight(owner)
        with local("test_owner") as owner:
            pin = neon_setup.provision(owner)
        with self.assertRaises(SystemExit), local("test_owner") as owner:
            neon_setup.provision(owner)
        with self.assertRaises(psycopg.OperationalError):
            local("leetcoach_app")
        with local("test_owner") as owner:
            owner.execute("ALTER ROLE leetcoach_app LOGIN")
        with patch.object(self.pg, "connect", local):
            with self.assertRaises(OSError):
                neon_setup.verify("leetcoach_app", "0" * 64)
            neon_setup.verify("leetcoach_app", pin)
            worker = self.pg.PostgresLedger(self.limits, "leetcoach_app", pin)
            self.assertFalse(worker.availability("shared-ingress", "a")["hint"])
            with local("test_owner") as owner:
                owner.execute("UPDATE leetcoach.control SET paused=0")
            ticket = worker.reserve("shared-ingress", "a", "test", "hint", "nonce")
            worker.settle(ticket, dict(promptTokens=10, completionTokens=20, totalTokens=30), False)
            with local("leetcoach_app") as db:
                self.assertEqual(db.execute("SELECT tokens, pending FROM leetcoach.attempts").fetchall(),
                                 [(30, 0)])
                with self.assertRaises(psycopg.errors.InsufficientPrivilege):
                    db.execute("UPDATE leetcoach.control SET secret=secret")

    def test_racing_workers_and_restart(self):
        start = Barrier(8)
        sent = []
        def call(i):
            start.wait()
            try:
                self.ledger(daily_tokens=9500).run("shared-ingress", str(i), str(i),
                                                  "hint", lambda _limit: sent.append(i), str(i))
            except HTTPException as err:
                self.assertEqual(err.status_code, 429)
        with ThreadPoolExecutor(8) as pool:
            list(pool.map(call, range(8)))
        self.assertEqual(len(sent), 1)
        self.assertEqual(self.ledger(daily_tokens=9500).availability("shared-ingress", "other"),
                         {"hint": False, "linked": False})
        with self.pg.connect("") as db:
            self.assertEqual(db.execute("SELECT tokens,micros,pending,request_key FROM leetcoach.attempts")
                             .fetchall(), [(9500, 3705, 0, b"")])

    def test_crash_recovery_replay_and_day_rollover(self):
        ledger = self.ledger()
        ticket = ledger.reserve("shared-ingress", "a", "problem", "linked", "nonce")
        with self.assertRaises(HTTPException):
            self.ledger().reserve("shared-ingress", "b", "another", "hint", "other")
        with self.assertRaises(SystemExit):
            self.pg.operate("recover-drained", "", self.pin)
        for command in ("pause", "recover-drained", "resume"):
            self.pg.operate(command, "", self.pin)
        with self.assertRaises(sqlite3.DatabaseError) as error:
            ledger.settle(ticket, {}, False)
        self.assertIn("Reservation missing", str(error.exception))
        for config, action, reason in (({}, "nonce", "AI_IN_FLIGHT"),
                                       ({"daily_requests": 1}, "second", "AI_DAILY_REQUESTS"),
                                       ({"daily_micros": 9800}, "third", "AI_DAILY_BUDGET")):
            with self.assertRaises(HTTPException) as caught:
                self.ledger(**config).reserve("shared-ingress", "new", "different", "hint", action)
            self.assertEqual(caught.exception.detail["reason"], reason)
        with self.pg.connect("") as db:
            db.execute("UPDATE leetcoach.attempts SET started=started-172800")
        self.ledger(daily_requests=1).run("shared-ingress", "a", "a", "hint", lambda _limit: None, "new")
        with self.pg.connect("") as db:
            self.assertEqual(db.execute("SELECT count(*) FROM leetcoach.attempts").fetchone()[0], 1)

    def test_metered_success_provider_cooldown_and_failure(self):
        from app.llm.starter_diagnostics import observe
        ledger = self.ledger()
        def generate(_limit):
            observe(dict(kind="linked_usage", promptTokens=10, completionTokens=20, totalTokens=30))
            return "generated"
        self.assertEqual(ledger.run("shared-ingress", "a", "one", "linked", generate, "1"), "generated")
        self.assertFalse(ledger.availability("shared-ingress", "a")["hint"])
        self.assertTrue(ledger.availability("shared-ingress", "b")["hint"])
        def rate_limited(_limit):
            raise HTTPException(429, headers={"Retry-After": "35"})
        with self.assertRaises(HTTPException):
            ledger.run("shared-ingress", "b", "two", "hint", rate_limited, "2")
        with self.assertRaises(HTTPException) as error:
            self.ledger().run("shared-ingress", "c", "three", "hint", self.fail, "3")
        self.assertEqual(error.exception.detail["reason"], "AI_COOLDOWN")
        with self.pg.connect("") as db:
            self.assertEqual(db.execute("SELECT tokens,micros FROM leetcoach.attempts ORDER BY id")
                             .fetchall(), [(30, 18), (9500, 3705)])

    def test_alpha_same_client_can_use_both_features_then_yields_to_another_client(self):
        from dotenv import dotenv_values
        self.limits = Limits.from_env(dotenv_values(BACKEND_DIR / "deploy" / "render.env.example"), hosted=True)
        peer = "shared-ingress"
        ledger = self.ledger()
        hint = ledger.reserve(peer, "a", "hint", "hint", "1")
        self.assertEqual(hint[1], 1500)
        self.assertFalse(ledger.availability(peer, "b")["linked"])  # single in-flight slot
        ledger.settle(hint, dict(promptTokens=680, completionTokens=736, totalTokens=1416), False)
        self.assertTrue(ledger.availability(peer, "a")["linked"])
        linked = self.ledger().reserve(peer, "a", "answer", "linked", "2")
        self.assertEqual(linked[1], 4984)
        ledger.settle(linked, dict(promptTokens=830, completionTokens=1702, totalTokens=2532), False)
        # Still enough tokens for a hint. Check the client and global RPM gates separately.
        self.assertFalse(ledger.availability(peer, "a")["hint"])
        self.assertTrue(ledger.availability(peer, "b")["hint"])
        with self.assertRaises(HTTPException) as error:
            ledger.reserve(peer, "a", "again", "hint", "3")
        self.assertEqual(error.exception.detail["reason"], "AI_RATE_LIMIT")
        third = ledger.reserve(peer, "b", "other", "hint", "4")
        ledger.settle(third, dict(promptTokens=600, completionTokens=200, totalTokens=800), False)
        self.assertFalse(self.ledger().availability(peer, "c")["hint"])
        with self.assertRaises(HTTPException) as error:
            self.ledger().reserve(peer, "c", "fourth", "hint", "5")
        self.assertEqual(error.exception.detail["reason"], "AI_RATE_LIMIT")
        with self.pg.connect("") as db:
            self.assertEqual(db.execute("SELECT tokens, micros FROM leetcoach.attempts ORDER BY id").fetchall(),
                             [(1416, 747), (2532, 1483), (800, 340)])

    def test_large_linked_answer_leaves_space_for_same_client_hint(self):
        ledger = self.ledger(minute_tokens=8000, client_rpm=2)
        ticket = ledger.reserve("shared-ingress", "a", "islands", "linked", "1")
        self.assertEqual(ticket[1], 6000)
        with self.pg.connect("") as db:
            self.assertEqual(db.execute("SELECT tokens, micros FROM leetcoach.attempts").fetchone(),
                             (7600, 4788))
        ledger.settle(ticket, dict(promptTokens=827, completionTokens=3999, totalTokens=4826), False)
        self.assertEqual(ledger.availability("shared-ingress", "a"), {"hint": True, "linked": False})
        ledger.run("shared-ingress", "a", "next", "hint", lambda cap: self.assertEqual(cap, 1500), "2")
        with self.pg.connect("") as db:
            # Missing usage on the second request retains the full reservation.
            self.assertEqual(db.execute("SELECT tokens, micros FROM leetcoach.attempts ORDER BY id").fetchall(),
                             [(4826, 3113), (3100, 1593)])

    def test_minute_token_guard_does_not_reset_with_new_handle(self):
        ledger = self.ledger(minute_tokens=8000)
        ticket = ledger.reserve("shared-ingress", "a", "first", "linked", "1")
        self.assertEqual(ticket[1], 6000)
        ledger.settle(ticket, dict(promptTokens=1600, completionTokens=6000, totalTokens=7600), False)
        with self.assertRaises(HTTPException) as error:
            self.ledger(minute_tokens=8000).run("shared-ingress", "b", "next", "hint", self.fail, "2")
        self.assertEqual(error.exception.detail["reason"], "AI_RATE_LIMIT")

    def test_minute_window_reserves_the_next_call_before_any_dispatch(self):
        ledger = self.ledger(minute_tokens=8000)
        ticket = ledger.reserve("shared-ingress", "a", "first", "hint", "1")
        self.assertEqual(ticket[1], 1500)
        ledger.settle(ticket, dict(promptTokens=904, completionTokens=1400, totalTokens=2304), False)
        # Last useful linked budget: 8000 - 2304 recent - 1600 prompt = 4096.
        next_worker = self.ledger(minute_tokens=8000)
        self.assertTrue(next_worker.availability("shared-ingress", "b")["linked"])
        calls = []
        next_worker.run("shared-ingress", "b", "second", "linked", calls.append, "2")
        self.assertEqual(calls, [4096])
        with self.pg.connect("") as db:
            self.assertEqual(db.execute("SELECT sum(tokens) FROM leetcoach.attempts").fetchone(), (8000,))
            db.execute("UPDATE leetcoach.attempts SET started=started-61")
        self.assertTrue(ledger.availability("shared-ingress", "c")["linked"])

    def test_insufficient_headroom_waits_instead_of_sending_a_short_bundle(self):
        ledger = self.ledger(minute_tokens=8000)
        ticket = ledger.reserve("shared-ingress", "a", "first", "linked", "1")
        ledger.settle(ticket, dict(promptTokens=905, completionTokens=1400, totalTokens=2305), False)
        self.assertEqual(ledger.availability("shared-ingress", "b"), {"hint": True, "linked": False})
        with self.assertRaises(HTTPException) as error:
            ledger.run("shared-ingress", "b", "second", "linked", self.fail, "2")
        self.assertEqual(error.exception.status_code, 429)
        self.assertIn(int(error.exception.headers["Retry-After"]), range(1, 61))
        with self.pg.connect("") as db:
            self.assertEqual(db.execute("SELECT count(*) FROM leetcoach.attempts").fetchone(), (1,))
        ledger.run("shared-ingress", "b", "third", "hint", lambda limit: self.assertEqual(limit, 1500), "3")
        self.assertFalse(ledger.availability("shared-ingress", "c")["hint"])

    def test_hosted_prompt_overrun_charges_actual_usage_and_pauses(self):
        ledger = self.ledger(minute_tokens=8000)
        ticket = ledger.reserve("shared-ingress", "a", "first", "linked", "1")
        ledger.settle(ticket, dict(promptTokens=1601, completionTokens=6000, totalTokens=7601), False)
        with self.pg.connect("") as db:
            self.assertEqual(db.execute("SELECT tokens, pending FROM leetcoach.attempts").fetchall(),
                             [(7601, 0)])
        with self.assertRaises(HTTPException) as error:
            self.ledger(minute_tokens=8000).reserve("shared-ingress", "b", "second", "hint", "2")
        self.assertEqual(error.exception.detail["reason"], "AI_PAUSED")

    def test_wrong_database_and_connection_loss_fail_closed(self):
        ledger = self.ledger()
        ledger._identity = "0" * 64
        self.assertIsNone(ledger.availability("shared-ingress", "a"))
        with self.assertRaises(HTTPException):
            ledger.run("shared-ingress", "a", "k", "hint", self.fail, "one")
        ledger = self.ledger()
        original = self.pg.connect
        with patch.object(self.pg, "connect", side_effect=[original(""), OSError("offline")]):
            with self.assertRaises(HTTPException) as caught:
                ledger.run("shared-ingress", "a", "k", "hint", lambda _limit: "hidden", "one")
            self.assertEqual(caught.exception.status_code, 503)
        self.assertFalse(self.ledger().availability("shared-ingress", "other")["hint"])
