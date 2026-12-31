"""One-time, interactive Alpha operator tool. Never included in the Docker image."""
import argparse
import getpass
import re
import secrets
import sys
import warnings

import psycopg
from psycopg import sql
from psycopg.conninfo import conninfo_to_dict

from app import postgres_ledger as ledger


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def destination(url, worker):
    require(url.startswith(("postgresql://", "postgres://")), "Use a direct PostgreSQL URL.")
    fields = conninfo_to_dict(url)
    host = fields.get("host", "")
    require(re.fullmatch(r"ep-[a-z0-9-]+(?:\.c-\d+)?\.us-west-2\.aws\.neon\.tech", host)
            and not host.split(".")[0].endswith("-pooler"),
            "Expected a direct Oregon Neon endpoint. Turn connection pooling off.")
    require(fields.keys() <= {"host", "port", "user", "password", "dbname", "sslmode", "channel_binding"}
            and fields.get("port", "5432") == "5432" and fields.get("password")
            and re.fullmatch(r"[a-zA-Z0-9_-]+", fields.get("dbname", ""))
            and re.fullmatch(r"[a-zA-Z0-9_-]+", fields.get("user", ""))
            and fields["dbname"] not in ("postgres", "template0", "template1"),
            "Use the unmodified direct connection string for the dedicated database.")
    require((fields["user"] == "leetcoach_app") == worker, "Wrong role for this operation.")
    return host, fields["dbname"]


def preflight(db, *, report=False):
    require(db.info.server_version // 10000 == 18, "Expected PostgreSQL 18.")
    db.execute("SET LOCAL search_path TO pg_catalog")
    require(db.execute("""
        SELECT datdba = current_user::regrole AND NOT pg_is_in_recovery()
        FROM pg_database WHERE datname=current_database()
    """).fetchone() == (True,), "Use the database owner on the writable primary.")
    found = db.execute("""
        SELECT to_regnamespace('leetcoach') IS NOT NULL,
               to_regclass('leetcoach.control') IS NOT NULL,
               to_regclass('leetcoach.attempts') IS NOT NULL,
               EXISTS (SELECT FROM pg_roles WHERE rolname='leetcoach_app'),
               EXISTS (SELECT FROM pg_tables WHERE schemaname NOT IN ('pg_catalog','information_schema'))
    """).fetchone()
    if report:
        print("Existing objects:", " ".join(f"{label}={value}" for label, value in zip(
            ("schema", "control", "attempts", "worker", "user_tables"), found)))
    require(not any(found), "Database, schema or role already in use. Stop and inspect. Do not reset.")


def provision(db):
    preflight(db)

    pin = ledger.initialize(db)
    db.execute("UPDATE leetcoach.control SET paused=1 WHERE id=1")
    # Neon requires an initial password before Console reset. Never log in with this one.
    db.execute(sql.SQL("CREATE ROLE leetcoach_app NOLOGIN NOINHERIT PASSWORD {}")
               .format(sql.Literal(secrets.token_urlsafe(32) + "aA1!")))
    name = sql.Identifier(db.info.dbname)
    db.execute(sql.SQL("REVOKE TEMPORARY ON DATABASE {} FROM PUBLIC").format(name))
    db.execute(sql.SQL("GRANT CONNECT ON DATABASE {} TO leetcoach_app").format(name))
    db.execute("GRANT USAGE ON SCHEMA leetcoach TO leetcoach_app")
    db.execute("""GRANT SELECT, UPDATE (failures, paused, retry_at, last_seen)
                  ON leetcoach.control TO leetcoach_app""")
    db.execute("""GRANT SELECT, INSERT, DELETE, UPDATE (action, tokens, micros, pending, request_key)
                  ON leetcoach.attempts TO leetcoach_app""")
    db.execute("GRANT USAGE ON SEQUENCE leetcoach.attempts_id_seq TO leetcoach_app")
    check_role(db, login=False)
    return pin


def check_role(db, login):
    require(db.execute("""
        SELECT rolcanlogin FROM pg_roles r WHERE rolname='leetcoach_app'
          AND NOT (rolsuper OR rolcreatedb OR rolcreaterole OR rolreplication OR rolbypassrls)
          AND NOT EXISTS (SELECT 1 FROM pg_auth_members WHERE member=r.oid)
          AND NOT has_database_privilege(r.oid,current_database(),'CREATE,TEMP')
          AND NOT has_schema_privilege(r.oid,'public','CREATE')
          AND NOT has_schema_privilege(r.oid,'leetcoach','CREATE')
          AND NOT has_column_privilege(r.oid,'leetcoach.control','secret','UPDATE')
          AND NOT has_table_privilege(r.oid,'leetcoach.control','DELETE,INSERT,TRUNCATE')
          AND NOT has_table_privilege(r.oid,'leetcoach.attempts','TRUNCATE')
    """).fetchone() == (login,), "Unexpected application privileges or login state. Stop.")


def verify(url, pin):
    # Use the same TLS, identity check, search path and row lock as the hosted worker.
    # Empty DML exercises permissions without adding test traffic or advancing the sequence.
    with ledger.transaction(url, pin) as (db, _):
        check_role(db, login=True)
        require(db.execute("SELECT current_user, paused FROM control WHERE id=1").fetchone()
                == ("leetcoach_app", 1), "Expected restricted account and paused ledger.")
        require(not db.execute("SELECT 1 FROM attempts LIMIT 1").fetchone(),
                "Existing usage found. Do not reinitialize.")
        db.execute("UPDATE control SET failures=0, paused=1, retry_at=0, last_seen=0 WHERE false")
        db.execute("""INSERT INTO attempts (started,network,install,request_key,kind,tokens,micros,pending)
                      SELECT 0,''::bytea,''::bytea,''::bytea,'hint',0,0,1 WHERE false RETURNING id""")
        db.execute("""UPDATE attempts SET pending=0,request_key=NULL,action=NULL,
                      tokens=0,micros=0 WHERE false""")
        db.execute("DELETE FROM attempts WHERE false")
    ledger.operate("status", url, pin)


def failure_reason(error):
    # libpq connection errors often have no SQLSTATE. Only emit fixed categories.
    # Never print raw exception text, SQL, connection parameters or a traceback.
    if isinstance(error.__context__, psycopg.Error):
        error = error.__context__
    code = getattr(error, "sqlstate", None)
    message = str(error).lower()
    for reason, patterns in (
        ("DNS resolution failed", ("translate host name", "name resolution", "getaddrinfo", "resolve host")),
        ("TLS hostname mismatch", ("does not match host", "hostname mismatch")),
        ("TLS trust verification failed", ("certificate verify", "root certificate", "certificate validation")),
        ("Channel binding failed", ("channel binding", "channel_binding")),
        ("Authentication failed", ("password authentication", "authentication failed", "no password supplied")),
        ("Connection timed out", ("timeout expired", "timed out", "connection timeout")),
        ("Network connection failed", ("connection refused", "network is unreachable", "no route to host")),
        ("Ledger identity mismatch", ("quota database identity mismatch",)),
    ):
        if any(pattern in message for pattern in patterns):
            return reason
    if code and re.fullmatch("[0-9A-Z]{5}", code):
        return f"PostgreSQL SQLSTATE {code}"
    return "Database connection error" if isinstance(error, (OSError, psycopg.Error)) else "Input error"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("check", "init", "verify"))
    action = parser.parse_args().action
    worker = action == "verify"
    require(sys.stdin.isatty() and sys.stderr.isatty(), "Run privately in an interactive terminal.")
    warnings.simplefilter("error", getpass.GetPassWarning)
    role = "leetcoach_app" if worker else "owner"
    url = getpass.getpass(f"Neon direct {role} URL (hidden): ").strip()
    host, database = destination(url, worker)
    if action == "check":
        with ledger.connect(url) as db:
            db.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ READ ONLY")
            preflight(db, report=True)
        print("PASS: verified TLS and owner connection, empty target. Read-only check complete.")
    elif worker:
        pin = input("Ledger SHA-256 (64 hex characters): ").strip()
        require(re.fullmatch("[0-9a-f]{64}", pin), "Invalid ledger fingerprint.")
        verify(url, pin)
        print("PASS: restricted login, pinned ledger, paused, zero attempts.")
    else:
        print(f"Target {host} / {database}. Confirm this is the empty, dedicated leetcoach-alpha database.")
        print("Creates paused ledger and NOLOGIN worker. Removes PUBLIC temporary-table rights here.")
        require(input("Type the database name to initialize: ").strip() == database, "Cancelled.")
        with ledger.connect(url) as db:
            print("Owner connected. Checking target and preparing transaction.")
            pin = provision(db)
            print("Committing setup.")
        print("LEETCOACH_AI_LEDGER_SHA256=" + pin)
        print("Save this fingerprint. Reset only leetcoach_app in Neon before granting LOGIN.")


if __name__ == "__main__":
    try:
        main()
    except (psycopg.Error, OSError, ValueError, EOFError, getpass.GetPassWarning) as error:
        raise SystemExit(f"Setup stopped. {failure_reason(error)}. "
                         "Check the target and existing schema before retrying.") from None
