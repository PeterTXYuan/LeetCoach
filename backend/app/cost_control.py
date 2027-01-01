"""Shared accounting. Never create a replacement ledger on a request."""
import argparse
from contextlib import closing, contextmanager
from dataclasses import dataclass
import hashlib
import hmac
import logging
from pathlib import Path
import secrets
import sqlite3
import time

from fastapi import HTTPException

from app.llm.base import HINT_OUTPUT_LIMIT, LINKED_OUTPUT_LIMIT
from app.llm.starter_diagnostics import observe, starter_observer


logger = logging.getLogger("uvicorn.error")
DAY = 86400
# Render's immutable prompt corpus is checked when building the release.
# The largest content is 1,241 Harmony tokens. Allow 359 more for framing.
HOSTED_PROMPT_TOKENS = 1600
MIN_LINKED_COMPLETION = 4096
MAX_HOSTED_LINKED_COMPLETION = 6000


@dataclass(frozen=True)
class Limits:
    db: Path | None
    max_input: int
    input_price: int
    output_price: int
    daily_tokens: int
    daily_micros: int
    client_tokens: int
    client_micros: int
    rpm: int
    client_rpm: int
    hints: int
    linked: int
    concurrency: int
    daily_requests: int | None = None
    minute_tokens: int | None = None

    @property
    def prompt_reserve(self):
        # max_input remains the independent bytes + envelope guard in billable().
        return HOSTED_PROMPT_TOKENS if self.minute_tokens is not None else self.max_input

    @classmethod
    def from_env(cls, env, *, hosted=False):
        def number(name, maximum=10**12):
            key = "LEETCOACH_AI_" + name
            value = env.get(key, "")
            if not value.isascii() or not value.isdecimal() or not 0 < int(value) <= maximum:
                raise ValueError(f"Missing or invalid positive limit {key}")
            return int(value)

        db = None if hosted else Path(env.get("LEETCOACH_AI_DB", ""))
        if db is not None and not db.is_absolute():
            raise ValueError("An absolute LEETCOACH_AI_DB is required")
        return cls(db, number("MAX_INPUT_TOKENS", 10**7),
                   number("INPUT_MICROS_PER_MILLION", 10**9),
                   number("OUTPUT_MICROS_PER_MILLION", 10**9),
                   number("DAILY_TOKENS"), number("DAILY_MICROS"),
                   number("CLIENT_DAILY_TOKENS"), number("CLIENT_DAILY_MICROS"),
                   number("RPM"), number("CLIENT_RPM"), number("CLIENT_DAILY_HINTS"),
                   number("CLIENT_DAILY_LINKED"), number("CONCURRENCY", 1 if hosted else 2),
                   number("DAILY_REQUESTS", 100) if hosted else None,
                   number("MINUTE_TOKENS", 8000) if hosted else None)

    def charge(self, prompt, completion):
        # Prices and budgets are integer millionths of a dollar. Round each call up.
        return (prompt * self.input_price + completion * self.output_price + 999999) // 1000000


def initialize(path):
    # Operator-only, once per durable volume. Refuse existing files, including catalogs.
    with path.open("xb"):
        pass
    path.chmod(0o600)
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("""CREATE TABLE control (
            id INTEGER PRIMARY KEY CHECK(id=1), secret BLOB NOT NULL, paused INTEGER DEFAULT 0,
            failures INTEGER DEFAULT 0, retry_at INTEGER DEFAULT 0, last_seen INTEGER DEFAULT 0)""")
        db.execute("INSERT INTO control(id, secret) VALUES(1, ?)", (secrets.token_bytes(32),))
        db.execute("""CREATE TABLE attempts (
            id INTEGER PRIMARY KEY, started INTEGER NOT NULL, network BLOB NOT NULL,
            install BLOB, request_key BLOB NOT NULL, kind TEXT NOT NULL,
            tokens INTEGER NOT NULL, micros INTEGER NOT NULL, pending INTEGER NOT NULL)""")
        db.execute("CREATE INDEX by_time ON attempts(started)")


def deny(reason, delay, status=429):
    observe({"kind": "admission", "reason": reason})
    raise HTTPException(status, detail={"reason": reason},
                        headers={"Retry-After": str(max(1, delay))})


@contextmanager
def transaction(path):
    # A short exclusive writer interval. Never hold the lock across a provider call.
    with closing(sqlite3.connect(path.as_uri() + "?mode=rw", uri=True, timeout=0.25)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        yield db


class Ledger:
    def __init__(self, limits, clock=time.time):
        self.limits = limits
        self.clock = clock

    @contextmanager
    def _transaction(self, *, read=False, settling=False):
        if read:
            with closing(sqlite3.connect(self.limits.db.as_uri() + "?mode=ro", uri=True, timeout=0.25)) as db:
                db.execute("BEGIN")
                yield db, int(self.clock())
        else:
            with transaction(self.limits.db) as db:
                yield db, int(self.clock())

    def _admission(self, db, now, network, install, kind, key=None):
        # Same snapshot rules for a read-only estimate and the authoritative
        # writer. Only the latter has a particular request to deduplicate.
        limits = self.limits
        output = HINT_OUTPUT_LIMIT if kind == "hint" else LINKED_OUTPUT_LIMIT

        day = now - now % DAY
        reset = day + DAY - now
        secret, paused, retry_at, last = db.execute(
            "SELECT secret, paused, retry_at, last_seen FROM control WHERE id=1").fetchone()
        if paused or now < last:
            deny("AI_PAUSED", 60, 503)
        if retry_at > now:
            deny("AI_COOLDOWN", retry_at - now, 503)

        def digest(text):
            return hmac.digest(secret, text.encode(), "sha256")

        # No raw addresses, install IDs, prompts, slugs or answers on disk.
        peer = digest("network:" + network)
        client = digest("install:" + install) if install else None
        fingerprint = digest("request:" + key) if key is not None else None
        active = db.execute("""SELECT count(*), count(CASE WHEN network=? OR install=? THEN 1 END),
                                      count(CASE WHEN request_key=? THEN 1 END)
                               FROM attempts WHERE pending=1""", (peer, client, fingerprint)).fetchone()
        if active[2]:
            deny("AI_IN_FLIGHT", 5)
        if active[1] or active[0] >= limits.concurrency:
            deny("AI_BUSY", 5)

        if limits.minute_tokens is not None:
            # Compute the dispatch cap under the same global lock as the reservation.
            # Wait for a useful answer rather than truncating to a tiny remainder.
            recent_tokens, oldest = db.execute(
                "SELECT coalesce(sum(tokens),0), min(started) FROM attempts WHERE started>?",
                (now - 60,)).fetchone()
            remaining = limits.minute_tokens - int(recent_tokens) - limits.prompt_reserve
            if kind == "linked":
                output = min(output, MAX_HOSTED_LINKED_COMPLETION)
            minimum = HINT_OUTPUT_LIMIT if kind == "hint" else MIN_LINKED_COMPLETION
            if remaining < minimum:
                deny("AI_RATE_LIMIT", oldest + 60 - now if oldest is not None else 60)
            output = min(output, remaining)
        tokens = limits.prompt_reserve + output
        cost = limits.charge(limits.prompt_reserve, output)

        def check(scope, value, rpm, token_cap, spend_cap):
            # Only fixed SQL fragments supplied below, never client input.
            recent, oldest = db.execute(
                f"SELECT count(*), min(started) FROM attempts WHERE started>? AND {scope}",
                (now - 60, value)).fetchone()
            if recent >= rpm:
                deny("AI_RATE_LIMIT", oldest + 60 - now)
            used, spent, calls, total = db.execute(
                f"""SELECT coalesce(sum(tokens),0), coalesce(sum(micros),0),
                           count(CASE WHEN kind=? THEN 1 END), count(*) FROM attempts WHERE started>=? AND {scope}""",
                (kind, day, value)).fetchone()
            if scope == "1=?" and limits.daily_requests and total >= limits.daily_requests:
                deny("AI_DAILY_REQUESTS", reset)
            if scope != "1=?" and calls >= (limits.hints if kind == "hint" else limits.linked):
                deny("AI_DAILY_REQUESTS", reset)
            if used + tokens > token_cap or spent + cost > spend_cap:
                deny("AI_DAILY_BUDGET", reset)
            return used, spent

        used, spent = check("1=?", 1, limits.rpm, limits.daily_tokens, limits.daily_micros)
        # Render's shared ingress gets the global bucket above plus individual install budgets.
        if network != "shared-ingress":
            check("network=?", peer, limits.client_rpm, limits.client_tokens, limits.client_micros)
        if client:
            check("install=?", client, limits.client_rpm, limits.client_tokens, limits.client_micros)
        return now, day, peer, client, fingerprint, output, tokens, cost, used, spent

    def availability(self, network, install):
        """Advisory only. A failed ledger read must never signal new capacity."""
        try:
            with self._transaction(read=True) as (db, now):
                result = {}
                for kind in ("hint", "linked"):
                    try:
                        self._admission(db, now, network, install, kind)
                        result[kind] = True
                    except HTTPException:
                        result[kind] = False
                return result
        except (sqlite3.Error, OSError, TypeError):
            return None

    def reserve(self, network, install, key, kind, action=None):
        limits = self.limits
        with self._transaction() as (db, now):
            now, day, peer, client, fingerprint, output, tokens, cost, used, spent = self._admission(
                db, now, network, install, kind, key)
            db.execute("DELETE FROM attempts WHERE started<? AND pending=0", (day - DAY,))
            db.execute("UPDATE control SET last_seen=?", (now,))
            attempt_id = db.execute("""INSERT INTO attempts
                (started, network, install, request_key, kind, tokens, micros, pending)
                VALUES(?,?,?,?,?,?,?,1) RETURNING id""",
                (now, peer, client, fingerprint, kind, tokens, cost)).fetchone()[0]
            if limits.db is None:
                if not action or not install:
                    deny("AI_CLIENT_REQUIRED", 60)
                digest = hashlib.sha256(action.encode()).digest()
                if db.execute("SELECT 1 FROM attempts WHERE action=?", (digest,)).fetchone():
                    deny("AI_IN_FLIGHT", 60)
                db.execute("UPDATE attempts SET action=? WHERE id=?", (digest, attempt_id))
        for percent in (50, 80, 95):
            if (used * 100 < limits.daily_tokens * percent <= (used + tokens) * 100 or
                    spent * 100 < limits.daily_micros * percent <= (spent + cost) * 100):
                logger.warning("AI reserved budget crossed %s%%", percent)
        return attempt_id, output

    def settle(self, ticket, usage, failed, cooldown=0):
        attempt_id, output = ticket
        limits = self.limits
        prompt, completion, total = (usage.get(k) for k in ("promptTokens", "completionTokens", "totalTokens"))
        measured = (all(type(v) is int and 0 <= v <= 10**8 for v in (prompt, completion, total))
                    and prompt > 0 and prompt + completion == total)
        with self._transaction(settling=True) as (db, now):
            if measured:
                if prompt > limits.prompt_reserve or completion > output:
                    # Never release funds on a broken provider/configuration assumption.
                    db.execute("UPDATE control SET paused=1")
                    logger.error("AI usage exceeded reservation. AI paused.")
                    db.execute("""UPDATE attempts SET tokens=?, micros=?
                                  WHERE id=? AND pending=1""",
                               (max(total, limits.prompt_reserve + output),
                                max(limits.charge(prompt, completion), limits.charge(limits.prompt_reserve, output)),
                                attempt_id))
                else:
                    db.execute("UPDATE attempts SET tokens=?, micros=? WHERE id=? AND pending=1",
                               (total, limits.charge(prompt, completion), attempt_id))
            # Missing or inconsistent metering, including timeouts, keeps the full charge.
            if db.execute("UPDATE attempts SET pending=0, request_key=? WHERE id=? AND pending=1",
                          (b"", attempt_id)).rowcount != 1:
                raise sqlite3.DatabaseError("Reservation missing")
            if failed:
                db.execute("UPDATE control SET failures=failures+1")
                if cooldown:
                    db.execute("UPDATE control SET retry_at=?, failures=0 WHERE retry_at<?",
                               (now + cooldown, now + cooldown))
                else:
                    db.execute("UPDATE control SET retry_at=?, failures=0 WHERE failures>=3",
                               (now + 60,))
            else:
                db.execute("UPDATE control SET failures=0")

    def run(self, network, install, key, kind, generate, action=None):
        try:
            ticket = self.reserve(network, install, key, kind, action)
        except (sqlite3.Error, OSError, TypeError):
            deny("AI_METER_UNAVAILABLE", 30, 503)

        usage = {}
        previous = starter_observer.get()

        def record(event):
            if event["kind"] in ("linked_usage", "hint_usage"):
                usage.update(event)
            if previous:
                previous(event)

        token = starter_observer.set(record)
        failed = True
        cooldown = 0
        try:
            response = generate(ticket[1])
            failed = False
            return response
        except HTTPException as exc:
            if exc.status_code == 429:
                hint = (exc.headers or {}).get("Retry-After", "")
                cooldown = min(86400, max(1, int(hint))) if hint.isdecimal() and len(hint) <= 5 else 60
            raise
        finally:
            starter_observer.reset(token)
            try:
                self.settle(ticket, usage, failed, cooldown)
            except (sqlite3.Error, OSError):
                # The committed reservation stays fully charged and occupies a slot.
                logger.error("AI settlement failed. Check the ledger before recovery.")
                deny("AI_METER_UNAVAILABLE", 30, 503)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "pause", "resume", "recover-drained", "status"))
    parser.add_argument("db", type=Path)
    args = parser.parse_args()
    path = args.db.resolve()
    if args.action == "init":
        initialize(path)
    with transaction(path) as connection:
        if args.action in ("pause", "resume"):
            connection.execute("UPDATE control SET paused=?", (int(args.action == "pause"),))
        if args.action == "recover-drained":
            if connection.execute("SELECT paused FROM control").fetchone() != (1,):
                parser.error("Pause AI and drain all workers first")
            connection.execute("UPDATE attempts SET pending=0, request_key=X'' WHERE pending=1")
        print("paused, retry_at:", connection.execute("SELECT paused,retry_at FROM control").fetchone())
        print("pending:", connection.execute("SELECT count(*) FROM attempts WHERE pending=1").fetchone()[0])
        print("UTC day attempts, tokens, microUSD:", connection.execute(
            "SELECT count(*),coalesce(sum(tokens),0),coalesce(sum(micros),0) FROM attempts WHERE started>=?",
            (int(time.time()) // DAY * DAY,)).fetchone())
