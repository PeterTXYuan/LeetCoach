"""Probe a real beta process without importing development settings into it."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from db_test_support import BACKEND_DIR
from app.release_catalog import build_release
from app.cost_control import initialize
from app.runtime import read_beta_settings


class BetaTests(unittest.TestCase):
    def environment(self, catalog, digest):
        return dict(LEETCOACH_ENV="beta", LEETCOACH_EXTENSION_ID="a" * 32,
                    LEETCOACH_RELEASE_DB=str(catalog), LEETCOACH_RELEASE_SHA256=digest,
                    LEETCOACH_LLM_PROVIDER="off")

    def test_configuration_fails_closed(self):
        config = self.environment(BACKEND_DIR / "missing.db", "a" * 64)
        self.assertIsNone(read_beta_settings({}))
        self.assertEqual(read_beta_settings({k: v for k, v in config.items()
                                            if k != "LEETCOACH_LLM_PROVIDER"}).provider, "off")
        with self.assertRaisesRegex(ValueError, "AI_DB"):
            read_beta_settings(dict(config, LEETCOACH_LLM_PROVIDER="groq",
                                    GROQ_API_KEY="fake", LEETCOACH_LLM_MODEL="fake"))
        for key, value in (
            ("LEETCOACH_ENV", "prod"), ("LEETCOACH_LLM_PROVIDER", "mock"),
            ("LEETCOACH_LLM_PROVIDER", "groq"), ("LEETCOACH_LLM_PROVIDER", ""),
            ("LEETCOACH_DATABASE_URL", "sqlite:///dev.db"), ("LEETCOACH_RELEASE_DB", "dev.db"),
            ("LEETCOACH_EXTENSION_ID", "*"), ("LEETCOACH_RELEASE_SHA256", "unknown"),
            ("LEETCOACH_ENABLE_LEGACY_STARTER", "true"),
        ):
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                read_beta_settings({**config, key: value})

    def test_render_settings_forbid_ephemeral_ledgers_and_unsafe_overrides(self):
        config = self.environment(BACKEND_DIR / "example.db", "e" * 64)
        from dotenv import dotenv_values
        settings = dotenv_values(BACKEND_DIR / "deploy" / "render.env.example")
        config = dict(settings, **config, LEETCOACH_HOSTING="render")
        self.assertTrue(read_beta_settings(config).hosted)
        config.update(LEETCOACH_LLM_PROVIDER="groq", GROQ_API_KEY="offline",
                      LEETCOACH_AI_POSTGRES_URL="postgresql://private@example.invalid/db",
                      LEETCOACH_AI_LEDGER_SHA256="f" * 64)
        hosted = read_beta_settings(config)
        self.assertNotIn("private@", repr(hosted))
        self.assertIsNone(hosted.limits.db)
        self.assertEqual((hosted.limits.rpm, hosted.limits.client_rpm, hosted.limits.concurrency), (3, 2, 1))
        self.assertEqual((hosted.limits.max_input, hosted.limits.prompt_reserve, hosted.limits.minute_tokens),
                         (8000, 1600, 8000))
        self.assertEqual(read_beta_settings(dict(config, LEETCOACH_AI_MINUTE_TOKENS="5696"))
                         .limits.minute_tokens, 5696)
        for k, v in (("LEETCOACH_AI_DB", "/tmp/local.db"), ("LEETCOACH_AI_POSTGRES_URL", ""),
                     ("LEETCOACH_AI_LEDGER_SHA256", ""), ("LEETCOACH_ENV", "development"),
                     ("LEETCOACH_TRUSTED_PROXY_IP", "127.0.0.1"), ("LEETCOACH_AI_CONCURRENCY", "2"),
                     ("LEETCOACH_AI_DAILY_REQUESTS", "101"), ("LEETCOACH_AI_DAILY_TOKENS", "200001"),
                     ("LEETCOACH_AI_MINUTE_TOKENS", "8001"), ("LEETCOACH_AI_MINUTE_TOKENS", "5695"),
                     ("LEETCOACH_AI_RPM", "11"), ("LEETCOACH_LLM_MODEL", "other")):
            with self.subTest(k=k), self.assertRaises(ValueError):
                read_beta_settings({**config, k: v})

    def test_immutable_catalog_and_private_routes(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "release catalog.db"
            build_release(path)
            env = {k: v for k, v in os.environ.items()
                   if not k.startswith(("LEETCOACH_", "GROQ_", "PYTHONPATH"))}
            env.update(self.environment(path, hashlib.sha256(path.read_bytes()).hexdigest()))
            ledger = Path(directory) / "usage.db"
            initialize(ledger)
            paid = {**env, "LEETCOACH_LLM_PROVIDER": "groq", "GROQ_API_KEY": "fake",
                    "LEETCOACH_LLM_MODEL": "offline", "LEETCOACH_AI_DB": str(ledger)}
            limits = dict(MAX_INPUT_TOKENS=30000, INPUT_MICROS_PER_MILLION=500000,
                          OUTPUT_MICROS_PER_MILLION=1000000, DAILY_TOKENS=40035,
                          DAILY_MICROS=50000, CLIENT_DAILY_TOKENS=50000, CLIENT_DAILY_MICROS=50000,
                          RPM=30, CLIENT_RPM=10, CLIENT_DAILY_HINTS=1, CLIENT_DAILY_LINKED=1,
                          CONCURRENCY=2)
            paid.update({"LEETCOACH_AI_" + k: str(v) for k, v in limits.items()})
            for phase in ("spend", "restart"):
                subprocess.run([sys.executable, "-B", "-c", METER_PROBE, phase], env=paid,
                               cwd=BACKEND_DIR, check=True, timeout=60)
            subprocess.run([sys.executable, "-B", "-c", HOSTED_PROBE],
                           env=dict(env, LEETCOACH_HOSTING="render"), cwd=BACKEND_DIR, check=True, timeout=60)
            subprocess.run([sys.executable, "-B", "-c", BETA_PROBE], env=env,
                           cwd=BACKEND_DIR, check=True, timeout=60)


HOSTED_PROBE = """
from fastapi.testclient import TestClient
from app.main import app, BETA

base = "/api/problems/two-sum"
approach = base + "/approaches/hash-map"
headers = {"X-LeetCoach-Install":"a"*32, "X-LeetCoach-Action":"b"*32}
import app.beta as boundary
boundary.monotonic = lambda: 100
with TestClient(app) as client:
    for path in ("/ready", "/health", "/docs", base + "/hints", approach + "/hints"):
        assert client.get(path).status_code == 404
    assert client.get("/api/ai/availability").json() == {"ai":"off"}
    assert client.get("/api/ai/availability?quota=1").status_code == 404
    assert client.get(base, headers={"Origin":"https://bad.test"}).status_code == 403
    assert client.options(base + "/hints", headers={"Origin":BETA.origin,
        "Access-Control-Request-Method":"POST",
        "Access-Control-Request-Headers":"x-leetcoach-install,x-leetcoach-action"}).is_success
    assert client.post(base + "/hints").status_code == 400
    assert client.post(base + "/hints", content="bad", headers=headers).status_code == 413
    for url in (base + "/hints", approach + "/hints", approach + "/guidance"):
        result = client.post(url, headers=headers, json={"language":"python"} if url.endswith("guidance") else None)
        assert result.json()["detail"]["reason"] == "AI_DISABLED"
    # Even many different handles, addresses and forged forwarding headers hit one cheap ingress cap.
    for n in range(21):
        result = client.post(base + "/hints", headers={**headers, "X-LeetCoach-Install": f"{n:032x}",
                             "X-Forwarded-For":f"192.0.2.{n}", "X-Real-IP":f"192.0.2.{n}"})
    assert result.status_code == 429 and "retry-after" in result.headers
    assert client.get(base).status_code == client.get(base + "/related").status_code == 200
"""


# Exercise the beta app in two separate interpreters. Fake only the SDK transport.
METER_PROBE = """
from concurrent.futures import ThreadPoolExecutor
from threading import Event
from types import SimpleNamespace as Obj
from unittest.mock import Mock, patch
import json
import sys
from fastapi.testclient import TestClient
from app.main import app, BETA
from app.cost_control import transaction

base = "/api/problems/two-sum"
approach = base + "/approaches/hash-map"
ledger = BETA.limits.db
# Make the two-process check independent of real UTC midnight.
app.state.ledger.clock = lambda: 200000
started, release = Event(), Event()

def send(**options):
    if options["max_completion_tokens"] == 1500:
        started.set()
        assert release.wait(5)
        content = json.dumps({"hints": ["What adds up?", "What value is missing?", "Which pair works?"]})
        return Obj(choices=[Obj(finish_reason="stop", message=Obj(content=content))],
                   usage=Obj(prompt_tokens=25, completion_tokens=10, total_tokens=35))
    assert options["max_completion_tokens"] == 10000
    raise TimeoutError("offline timeout")

sdk = Mock()
sdk.chat.completions.create.side_effect = send
with (patch("groq.Groq", return_value=sdk),
      TestClient(app, client=("192.0.2.1", 5010)) as first,
      TestClient(app, client=("192.0.2.2", 5011)) as second):
    assert first.get("/ready").json()["ai"] == "groq"
    availability = "/api/ai/availability"
    quota = availability + "?quota=true"
    status = first.get(availability)
    assert status.json() == {"ai": "groq"}
    assert status.headers["cache-control"] == "no-store"
    assert first.get(availability, headers={"Origin":"https://other.test"}).status_code == 403
    assert first.get(quota, headers={"X-LeetCoach-Install":"bad"}).status_code == 400
    assert status.headers["x-leetcoach-ai"] == "groq"
    assert status.headers["x-leetcoach-contract"] == first.get(base).headers["x-leetcoach-contract"]
    assert not sdk.chat.completions.create.called
    revision = first.get(base).headers["x-leetcoach-revision"]
    with patch.dict("os.environ", LEETCOACH_LLM_MODEL="different"):
        assert first.get(base).headers["x-leetcoach-revision"] != revision
        assert first.get(availability).headers["x-leetcoach-contract"] == status.headers["x-leetcoach-contract"]
    assert first.get(base).headers["x-leetcoach-revision"] == revision
    if sys.argv[1] == "spend":
        headers = {"X-LeetCoach-Install": "a"*32}
        assert first.get(quota, headers=headers).json() == {"ai":"groq", "quota":{"hint":True, "linked":True}}
        assert first.post(approach + "/guidance", json={"language":"python", "extra":"x"}).status_code == 422
        assert first.get(base + "/hints", headers={"X-LeetCoach-Install":"bad"}).status_code == 400
        assert first.options(base + "/hints", headers={"Origin": BETA.origin,
            "Access-Control-Request-Method":"GET", "Access-Control-Request-Headers":"x-leetcoach-install"}).is_success
        with ThreadPoolExecutor(1) as pool:
            pending = pool.submit(first.get, base + "/hints", headers=headers)
            try:
                assert started.wait(5)
                duplicate = second.get(approach + "/hints")
                assert duplicate.status_code == 429 and duplicate.json()["detail"]["reason"] == "AI_IN_FLIGHT"
                assert first.get(base + "/related").status_code == 200
            finally:
                release.set()
            assert pending.result().status_code == 200
        denied = first.get(approach + "/hints", headers={"X-Forwarded-For":"192.0.2.88",
            "X-Real-IP":"192.0.2.99", "X-LeetCoach-Install":"b"*32})
        assert denied.status_code == 429 and denied.json()["detail"]["reason"] == "AI_DAILY_REQUESTS"
        assert second.get(quota, headers=headers).json()["quota"] == {"hint":False,"linked":True}
        assert second.get(quota).json()["quota"]["hint"] is True
        assert second.get(base + "/hints", headers=headers).status_code == 429
        r = first.post(approach + "/guidance", json={"language":"python"})
        assert r.status_code == 504, r.text
        assert sdk.chat.completions.create.call_count == 2
        with transaction(ledger) as db:
            assert db.execute("SELECT tokens,micros,pending FROM attempts ORDER BY id").fetchall() == [
                (35,23,0),(40000,25000,0)]
    else:
        for r in (second.get(base + "/hints"), second.get(approach + "/hints"),
                  second.post(approach + "/guidance", json={"language":"java"})):
            assert r.status_code == 429 and r.json()["detail"]["reason"] == "AI_DAILY_BUDGET"
            assert 1 <= int(r.headers["retry-after"]) <= 86400
        assert second.get(base).status_code == 200
        with transaction(ledger) as db:
            db.execute("UPDATE control SET paused=1")
        assert second.get(base + "/hints").json()["detail"]["reason"] == "AI_PAUSED"
        assert second.get(quota).json()["quota"] == {"hint":False, "linked":False}
        ledger.unlink()
        assert second.get(quota).json()["quota"] is None and not ledger.exists()
        assert second.get(base + "/hints").status_code == 503
        assert second.get(base + "/related").status_code == 200 and not ledger.exists()
        sdk.chat.completions.create.assert_not_called()
"""


BETA_PROBE = """
from dataclasses import replace
import hashlib
import io
import logging
import sqlite3
import sys
from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError
from app.beta import ReleaseGate
from app.main import app, engine, BETA
from app.llm.starter_diagnostics import observe

logs = io.StringIO()
logger = logging.getLogger('uvicorn.error')
logger.setLevel(logging.INFO)
logger.addHandler(logging.StreamHandler(logs))

@app.get('/probe')
def fail():
    observe({'kind': 'hint_usage', 'totalTokens': 42, 'content': 'secret-example'})
    observe({'kind': 'failure', 'stage': 'secret-example'})
    observe({'kind': 'quality', 'warnings': 3})
    raise RuntimeError('secret-example')

path = BETA.catalog
assert not ReleaseGate(engine, replace(BETA, digest='0' * 64)).ready()
assert 'app.llm.mock_provider' not in sys.modules
with engine.connect() as db:
    try:
        db.exec_driver_sql('DELETE FROM problems WHERE 0')
    except OperationalError as err:
        assert 'readonly' in str(err)
    else:
        raise AssertionError('Writable catalog')

base = '/api/problems/two-sum'
approach = base + '/approaches/hash-map'
with TestClient(app, client=("127.0.0.1", 54321)) as client:
    assert client.get('/ready').json() == {'status': 'ready', 'ai': 'off'}
    headers = {'Origin': BETA.origin}
    res = client.get(base, headers=headers)
    assert res.json()['slug'] == 'two-sum'
    assert len(res.headers['x-leetcoach-revision']) == 64
    assert res.headers['x-leetcoach-ai'] == 'off'
    assert 'X-LeetCoach-AI' in res.headers['access-control-expose-headers']
    available = client.get('/api/ai/availability?quota=true', headers=headers)
    assert available.json() == {'ai':'off'}
    assert res.headers['x-leetcoach-contract'] == available.headers['x-leetcoach-contract']
    assert available.headers['access-control-allow-origin'] == BETA.origin
    assert 'X-LeetCoach-Revision' in res.headers['access-control-expose-headers']
    assert res.headers['access-control-allow-origin'] == BETA.origin
    assert res.headers['cache-control'] == 'no-store'
    assert client.get(base + '/related').status_code == 200
    assert client.get(base, headers={'Origin': 'chrome-extension://' + 'b'*32}).status_code == 403
    assert client.options(approach + '/guidance', headers={**headers,
        'Access-Control-Request-Method':'POST','Access-Control-Request-Headers':'content-type'}).is_success
    assert client.get('/docs').status_code == client.get('/openapi.json').status_code == 404
    for suffix in ('/solution', '/starter-code/batch', '/starter-code'):
        assert client.post(approach + suffix, json={}).status_code == 404
    for r in (client.get(base + '/hints'), client.get(approach + '/hints'),
              client.post(approach + '/guidance', json={'language':'python'})):
        assert r.status_code == 503 and r.json()['detail']['reason'] == 'AI_DISABLED'
    assert client.post(approach + '/guidance', content='x'*1025).status_code == 413
    r = client.post(approach + '/guidance', json={'language':'java', 'extra':'secret-example'})
    assert r.status_code == 422 and 'secret-example' not in r.text
    r = client.get('/probe?secret-example')
    assert r.status_code == 500 and 'secret-example' not in r.text + logs.getvalue()
    assert '"totalTokens": 42' in logs.getvalue()
    assert '"warnings": 3' in logs.getvalue() and '"failure": "other"' in logs.getvalue()
    path.with_name(path.name + '-wal').touch()
    assert client.get('/ready').status_code == 503
    path.with_name(path.name + '-wal').unlink()
    engine.dispose()
    with sqlite3.connect(path) as db:
        db.execute("UPDATE alembic_version SET version_num='0002'")
    db.close()
    assert client.get('/health').status_code == 200
    assert client.get('/ready').status_code == client.get(base).status_code == 503
    assert not ReleaseGate(engine, replace(BETA, digest=hashlib.sha256(path.read_bytes()).hexdigest())).ready()
    engine.dispose()
    path.unlink()
    assert client.get('/ready').status_code == 503 and not path.exists()
"""
