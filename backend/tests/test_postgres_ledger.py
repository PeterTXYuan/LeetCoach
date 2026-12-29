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

    def test_racing_workers_and_restart(self):
        start = Barrier(8)
        sent = []
        def call(i):
            start.wait()
            try:
                self.ledger(daily_tokens=9500).run("shared-ingress", str(i), str(i),
                                                  "hint", lambda: sent.append(i), str(i))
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
        self.ledger(daily_requests=1).run("shared-ingress", "a", "a", "hint", lambda: None, "new")
        with self.pg.connect("") as db:
            self.assertEqual(db.execute("SELECT count(*) FROM leetcoach.attempts").fetchone()[0], 1)

    def test_metered_success_provider_cooldown_and_failure(self):
        from app.llm.starter_diagnostics import observe
        ledger = self.ledger()
        def generate():
            observe(dict(kind="linked_usage", promptTokens=10, completionTokens=20, totalTokens=30))
            return "generated"
        self.assertEqual(ledger.run("shared-ingress", "a", "one", "linked", generate, "1"), "generated")
        self.assertFalse(ledger.availability("shared-ingress", "a")["hint"])
        self.assertTrue(ledger.availability("shared-ingress", "b")["hint"])
        def rate_limited():
            raise HTTPException(429, headers={"Retry-After": "35"})
        with self.assertRaises(HTTPException):
            ledger.run("shared-ingress", "b", "two", "hint", rate_limited, "2")
        with self.assertRaises(HTTPException) as error:
            self.ledger().run("shared-ingress", "c", "three", "hint", self.fail, "3")
        self.assertEqual(error.exception.detail["reason"], "AI_COOLDOWN")
        with self.pg.connect("") as db:
            self.assertEqual(db.execute("SELECT tokens,micros FROM leetcoach.attempts ORDER BY id")
                             .fetchall(), [(30, 18), (9500, 3705)])

    def test_minute_token_guard_does_not_reset_with_new_handle(self):
        ledger = self.ledger(minute_tokens=8000)
        ticket = ledger.reserve("shared-ingress", "a", "first", "linked", "1")
        ledger.settle(ticket, dict(promptTokens=1000, completionTokens=7100, totalTokens=8100), False)
        with self.assertRaises(HTTPException) as error:
            self.ledger(minute_tokens=8000).run("shared-ingress", "b", "next", "hint", self.fail, "2")
        self.assertEqual(error.exception.detail["reason"], "AI_RATE_LIMIT")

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
                ledger.run("shared-ingress", "a", "k", "hint", lambda: "hidden", "one")
            self.assertEqual(caught.exception.status_code, 503)
        self.assertFalse(self.ledger().availability("shared-ingress", "other")["hint"])
