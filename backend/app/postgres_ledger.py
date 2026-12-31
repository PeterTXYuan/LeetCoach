"""Dedicated hosted accounting database. No network access until admission or an operator command."""
import argparse
from contextlib import contextmanager
import hashlib
import hmac
import os
import secrets
import ssl
from threading import BoundedSemaphore

import psycopg

from app.cost_control import DAY, Ledger


def connect(dsn):
    # Binary psycopg can bundle an OpenSSL whose compiled trust paths don't
    # exist on the host. Pass the OS bundle resolved by Python when available.
    roots = ssl.get_default_verify_paths().cafile or "system"
    return psycopg.connect(dsn, sslmode="verify-full", sslrootcert=roots,
                           channel_binding="require", connect_timeout=4,
                           tcp_user_timeout=5000, prepare_threshold=None)


def initialize(db):
    """Run once, as schema owner, in a new database. DDL and identity commit together."""
    db.execute("CREATE SCHEMA leetcoach")
    db.execute("""CREATE TABLE leetcoach.control (
        id integer PRIMARY KEY CHECK(id=1), secret bytea NOT NULL CHECK(length(secret)=32),
        paused integer NOT NULL DEFAULT 0, failures integer NOT NULL DEFAULT 0,
        retry_at bigint NOT NULL DEFAULT 0, last_seen bigint NOT NULL DEFAULT 0)""")
    db.execute("""CREATE TABLE leetcoach.attempts (
        id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, started bigint NOT NULL,
        network bytea NOT NULL, install bytea NOT NULL, request_key bytea NOT NULL,
        kind text NOT NULL, tokens bigint NOT NULL, micros bigint NOT NULL,
        pending integer NOT NULL CHECK(pending IN (0,1)), action bytea UNIQUE)""")
    db.execute("CREATE INDEX by_time ON leetcoach.attempts(started)")
    secret = secrets.token_bytes(32)
    db.execute("INSERT INTO leetcoach.control(id, secret) VALUES(1,%s)", (secret,))
    return hashlib.sha256(secret).hexdigest()


class Statements:
    """Only the ledger's fixed parameterized SQL uses this placeholder conversion."""
    def __init__(self, connection):
        self.connection = connection

    def execute(self, sql, args=()):
        return self.connection.execute(sql.replace("?", "%s"), args)


@contextmanager
def transaction(dsn, identity, read=False):
    try:
        with connect(dsn) as db:
            if read:
                db.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ READ ONLY")
            else:
                db.execute("SET TRANSACTION ISOLATION LEVEL READ COMMITTED")
            db.execute("SET LOCAL search_path TO pg_catalog, leetcoach, pg_temp")
            db.execute("SET LOCAL lock_timeout = '800ms'")
            db.execute("SET LOCAL statement_timeout = '2s'")
            db.execute("SET LOCAL idle_in_transaction_session_timeout = '5s'")
            # All mutations serialize here, including settlement, pause and recovery.
            row = db.execute("SELECT secret FROM control WHERE id=1" +
                             ("" if read else " FOR UPDATE")).fetchone()
            if not row or not hmac.compare_digest(hashlib.sha256(row[0]).hexdigest(), identity):
                raise OSError("Quota database identity mismatch")
            now = db.execute("SELECT floor(extract(epoch FROM clock_timestamp()))::bigint").fetchone()[0]
            yield Statements(db), now
    except (psycopg.Error, ValueError):
        # Handle connection, query and ambiguous commit failures identically.
        raise OSError("Quota database unavailable") from None


class PostgresLedger(Ledger):
    def __init__(self, limits, dsn, identity):
        super().__init__(limits)
        self._dsn = dsn
        self._identity = identity
        self._connections = BoundedSemaphore(3)
        # Keep a separate lane for settling the one admitted call during an ingress burst.
        self._settlements = BoundedSemaphore(1)

    @contextmanager
    def _transaction(self, *, read=False, settling=False):
        slots = self._settlements if settling else self._connections
        if not slots.acquire(timeout=0.25):
            raise OSError("Quota connection limit")
        try:
            with transaction(self._dsn, self._identity, read) as result:
                yield result
        finally:
            slots.release()


def operate(action, dsn, identity):
    if action == "init":
        with connect(dsn) as db:
            digest = initialize(db)
        print("LEETCOACH_AI_LEDGER_SHA256=" + digest)
        return
    with transaction(dsn, identity, read=action == "status") as (db, now):
        if action in ("pause", "resume"):
            db.execute("UPDATE control SET paused=?", (int(action == "pause"),))
        if action == "recover-drained":
            if db.execute("SELECT paused FROM control").fetchone() != (1,):
                raise SystemExit("Pause AI and drain every worker first")
            db.execute("UPDATE attempts SET pending=0, request_key=? WHERE pending=1", (b"",))
        print("paused, retry_at:", db.execute("SELECT paused, retry_at FROM control").fetchone())
        print("pending:", db.execute("SELECT count(*) FROM attempts WHERE pending=1").fetchone()[0])
        print("UTC day attempts, tokens, microUSD:", db.execute(
            "SELECT count(*),coalesce(sum(tokens),0),coalesce(sum(micros),0) FROM attempts WHERE started>=?",
            (now - now % DAY,)).fetchone())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "pause", "resume", "recover-drained", "status"))
    args = parser.parse_args()
    try:
        operate(args.action, os.environ["LEETCOACH_AI_POSTGRES_URL"],
                os.environ.get("LEETCOACH_AI_LEDGER_SHA256", ""))
    except (KeyError, ValueError, psycopg.Error, OSError):
        raise SystemExit("Ledger command failed. Check credentials, identity, schema and connectivity.") from None
