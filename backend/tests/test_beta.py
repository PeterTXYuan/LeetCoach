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
from app.runtime import read_beta_settings


class BetaTests(unittest.TestCase):
    def environment(self, catalog, digest):
        return dict(LEETCOACH_ENV="beta", LEETCOACH_EXTENSION_ID="a" * 32,
                    LEETCOACH_RELEASE_DB=str(catalog), LEETCOACH_RELEASE_SHA256=digest,
                    LEETCOACH_LLM_PROVIDER="off")

    def test_configuration_fails_closed(self):
        config = self.environment(BACKEND_DIR / "missing.db", "a" * 64)
        self.assertIsNone(read_beta_settings({}))
        for key, value in (
            ("LEETCOACH_ENV", "prod"), ("LEETCOACH_LLM_PROVIDER", "mock"),
            ("LEETCOACH_LLM_PROVIDER", "groq"), ("LEETCOACH_LLM_PROVIDER", ""),
            ("LEETCOACH_DATABASE_URL", "sqlite:///dev.db"), ("LEETCOACH_RELEASE_DB", "dev.db"),
            ("LEETCOACH_EXTENSION_ID", "*"), ("LEETCOACH_RELEASE_SHA256", "unknown"),
            ("LEETCOACH_ENABLE_LEGACY_STARTER", "true"),
        ):
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                read_beta_settings({**config, key: value})

    def test_immutable_catalog_and_private_routes(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "release catalog.db"
            build_release(path)
            env = {k: v for k, v in os.environ.items()
                   if not k.startswith(("LEETCOACH_", "GROQ_", "PYTHONPATH"))}
            env.update(self.environment(path, hashlib.sha256(path.read_bytes()).hexdigest()))
            subprocess.run([sys.executable, "-B", "-c", BETA_PROBE], env=env,
                           cwd=BACKEND_DIR, check=True, timeout=60)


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
with TestClient(app) as client:
    assert client.get('/ready').json() == {'status': 'ready', 'ai': 'off'}
    headers = {'Origin': BETA.origin}
    res = client.get(base, headers=headers)
    assert res.json()['slug'] == 'two-sum'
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
