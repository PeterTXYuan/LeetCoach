# Private beta deployment readiness

**Ready for PM review and a private, AI-off hosting rehearsal. External access remains closed.** This covers the repository work for P0-05 and the local preparation for P0-09 in the [launch audit](launch_readiness_audit.md). The approved runtime baseline is `fe3283300a0345f96a4726da3607996a978af1e6`. Deployment changes remain uncommitted. No hosting was purchased or deployed, extension published, live model called or generated program executed by the API.

## What changed

- **Extension.** `npm run build` retains local development in `dist/`. `npm run build:beta` writes `dist-beta/` and requires a single bare HTTPS DNS origin on port 443, with no explicit port. Vite uses the same value for every API client, manifest host permission and extension-page `connect-src`. It checks emitted files for loopback references, common secret patterns and legacy generation paths. The beta client refuses development mock responses. An AI-disabled response leaves editorial features usable.
- **Permissions.** Both manifests request `sidePanel`, `storage`, the LeetCode host and the selected API host. The general `tabs` permission was removed. URL and title access relies on matching host access. [Chrome tabs API](https://developer.chrome.com/docs/extensions/reference/api/tabs), [Chrome match patterns](https://developer.chrome.com/docs/extensions/develop/concepts/match-patterns). A real Chrome profile check remains necessary.
- **Service.** The [Linux unit](../backend/deploy/leetcoach.service) pins beta mode and runs one non-root Uvicorn worker on loopback with restart supervision, restricted filesystem access, bounded concurrency and backlog, no reload, access log, WebSockets or forwarded-header trust. Beta ignores development dotenv settings. Invalid configuration, development DB overrides, mocks and the legacy feature flag fail at startup. AI must be explicitly off or configured with a model and server-side credential. Leave it off.
- **Routes.** Beta offers GET health, readiness, problem analysis, related problems and both hint routes, plus POST linked guidance. Legacy standalone generation, OpenAPI and interactive docs are absent. Only the configured Chrome extension origin is allowed when Origin is supplied. Requests can omit Origin, so private access control must be enforced independently. POST requires a bounded Content-Length up to 1 KiB. Unexpected guidance fields and invalid paths are rejected. Beta responses use `no-store`. AI off returns 503 with `AI_DISABLED`. Existing local browser caches can still show previously saved guidance.
- **Catalog.** Each release carries its own read-only immutable SQLite artifact. Build-time source parity includes child records and all primary language contexts. Startup requires the trusted SHA-256, SQLite integrity and foreign keys, revision `0003`, expected totals and exactly one primary per problem. Readiness rechecks the file identity, sidecars and revision without hashing the file per request or contacting Groq. Missing or replaced data blocks catalog routes. Keep files immutable and restart the process on any release switch.
- **Observability.** Structured request events include endpoint name, HTTP status, duration in ms and, when available, token counts, warning count, validation stage and execution status. The service suppresses request bodies, raw URLs, exceptions and provider output in these events. Invalid request responses omit echoed input. Configure the edge and host logs separately. A successful readiness check confirms local configuration and catalog availability only. Policy 9 execution remains `NOT_RUN`. Static parsing cannot establish answer correctness.

## Verification evidence

| Check | Result |
| --- | --- |
| Windows backend, Python 3.13 | 183 existing tests passed across seven isolated groups, plus two new beta tests. 39 beta, hint and linked regressions passed in the final targeted run, counted once in the 185 total. |
| Beta isolation | Subprocess tests verified configuration rejection, read-only SQL, bad digest, wrong migration, sidecar, missing and changed file, restricted origins and routes, AI off, input bounds, redaction and safe telemetry. |
| Extension | 132/132 tests on each of Windows and Linux. Development and beta builds passed on both. The five beta files matched byte for byte with `https://api.example.test`. Invalid HTTP loopback build rejected. Beta panel JS SHA-256 `930a64f7b3a4b2610f63969b07e891e3db7d6d55d0699c214285ad8bce65d28a`. |
| Clean Linux build | Ubuntu under WSL, glibc x86-64, Python 3.14.4, pip 26.3.1, Node 22.13.1, npm 11.7.0. Clean wheel installation with hashes, `pip check`, clean `npm ci` and `systemd-analyze verify` passed. The supervisor itself was not installed or exercised as a system service. |
| Fresh release and restored copy | 40 legacy + 965 approved = 1,005 real, zero synthetic, 1,400 approaches, 4,020 contexts. All slugs and approach IDs pass route format checks. No source drift, pending child deletions, integrity or FK errors. Development and previous release file hashes unchanged. |
| Timed recovery | Independent local copy, digest checks, read-only full parity in 13.72 s. Including non-root Uvicorn startup and 12 HTTP probes, 14.50 s total. Probed static data, AI-off responses, blocked legacy/docs, then removed the disposable DB. Readiness and data went to 503 while liveness stayed 200. Timing excludes provisioning, wheel installation and off-host retrieval. |
| Dependencies | Initial npm audit reported 13 affected packages. Updated lock, Vite 6.4.6, Vitest 4.1.12 and jsdom 29.1.1. Updated FastAPI to 0.168.4 to clear old Starlette findings, and python-dotenv to 1.2.4. Linux lock includes Starlette 1.11.2. Final `npm audit` and `pip-audit` of all 35 pinned Linux distributions returned zero known findings. Groq client construction with a dummy credential worked offline. Starlette warns about future TestClient HTTPX support. Track the test transport upgrade separately. |
| Packaging | Allowlisted application modules, requirements lock, catalog and checksums only. No evaluation runner, development fixtures, env files, tests or draft archives. Credential-pattern scans passed after distinguishing embedded `bitmask-` terms from key prefixes. Scans are heuristic. Reviewed dependency license metadata and Tree-sitter's bundled MIT license. Retain notices and review distribution obligations including CC-BY and MPL components before distribution. |

Linux rehearsal catalog SHA-256 was `ac03759cf2c29bdbf4411ee6252a6c0d15d029b3e61c62cfbdbd4c04659bce05`. The SHA-256 of `SHA256SUMS` was `feb24aafc74f2670dca392ffb268d5463861869cb565cbc46371146191c44554`. Record each trusted build's own digests outside its payload. Source line endings, platform and SQLite versions can change artifact bytes.

## Repeatable release procedure

Use a clean checkout of the reviewed revision. Run with no credentials or development database configuration. Stop on any failed command and discard that candidate. Never distribute a leftover output directory from a previous build.

### Extension

```sh
set -eu
npm ci
npm audit
npm test
npm run build
LEETCOACH_API_ORIGIN=https://api.example.test npm run build:beta
cat dist-beta/manifest.json
sha256sum dist-beta/*.* dist-beta/assets/*
```

Replace the reserved example origin with the approved private hostname before building for testers. Confirm the final host permissions, CSP, absence of local endpoints and artifact hashes. Keep `dist/` for developers. Distribute only reviewed `dist-beta/` contents through the eventual approved channel. No build-time API keys.

### Backend

Run from `backend/` on the tested Linux architecture with CPython 3.14 and venv support. The [builder](../backend/deploy/build.sh) requires a **new absolute output path**. The parent must already exist. Run the source tests in a separate development environment with `requirements-dev.txt` using `python -B -m unittest discover -s backend/tests` from the repository root.

```sh
set -eu
umask 077
work=$(mktemp -d)
python3.14 -m venv "$work/build-env"
. "$work/build-env/bin/activate"
python -m pip install pip==26.3.1
python -m pip install --require-hashes --only-binary=:all: -r requirements-linux.lock
sh deploy/build.sh "$work/release"
systemd-analyze verify --man=no deploy/leetcoach.service
(cd "$work/release" && sha256sum -c SHA256SUMS)
```

Use a separate audit environment for `pip-audit`. Extract the exact package pins with `awk '/==/ {print $1}' requirements-linux.lock > "$work/pins.txt"` and run `pip-audit --disable-pip --no-deps -r "$work/pins.txt"`. Repeat audits on the release date. Update hashes deliberately when changing dependencies or target platforms. Keep the lock, reviewed source revision, release manifest digest, catalog digest and extension digest together in the deployment record.

### Host handoff after owner approval

1. Use an isolated private ingress with a trusted TLS certificate, an explicit hostname and a VPN or equivalent tester access boundary. Reject untrusted hosts, large bodies, long headers and slow requests at ingress. Deny direct worker access, arbitrary forwarding headers and proxy retries. Keep `/health` and `/ready` internal. For Alpha, allow `GET /api/ai/availability` through the same private ingress as the coaching API, including its optional `?quota=true` flag. Preserve CORS preflight, the existing `X-LeetCoach-Install` header and exposed coaching headers. Never cache this response. Test the extension from inside the private boundary with both probes blocked. Disable caching and redact request paths, client addresses and headers from retained logs. Set initial upstream timeouts near 23 s for hints and 33 s for guidance, inside the panel's 25/35 s deadlines. Measure before admitting traffic.
2. Transfer the verified release to a new directory under `/opt/leetcoach/releases/`. Compare the SHA-256 of `SHA256SUMS` with the independently trusted digest before running `sha256sum -c SHA256SUMS`. Reject unexpected files. In the new directory create `.venv` with the same Python and install the locked wheels as above. Run `.venv/bin/python -m pip check`. Do not copy a builder virtual environment. Keep the release root-owned, with the `leetcoach` service group granted read and directory traversal plus execute on required binaries. The build starts owner-only, so set these permissions explicitly. Grant no application write access.
3. Provision the dedicated unprivileged account and group. Install the unit as root-owned mode 0644. Use the [example settings](../backend/deploy/beta.env.example) to create `/etc/leetcoach/beta.env` as root-only mode 0600. Fill in the catalog digest and one stable Chrome extension ID. Leave AI off, with no provider key. No Codex credentials, shell profiles or project dotenv files belong on the host.
4. Drain the old worker, retain the old settings, point `/opt/leetcoach/current` at the new directory and restart the unit after daemon reload. Probe `/health` and `/ready` directly on loopback. Require HTTP 200 and `{"status":"ready","ai":"off"}`. Check `/api/problems/two-sum` and its `/related` route. Verify both hint routes and linked guidance return `AI_DISABLED`, and docs and legacy endpoints return 404. A live process with failed readiness must remain out of rotation.
5. Before inviting testers, repeat through the actual private ingress with an authorized clean Chrome profile and no local backend. Confirm navigation, access loss, static coaching, AI-off behavior and destination host. Check an unauthorized client is denied even without Origin. Test supervisor restart and resource limits. Keep AI off throughout these checks.

### Restore, rollback and alerts

Back up the complete verified immutable payload before switching versions. Keep the previous service, catalog, wheel inputs, extension build and matching non-secret settings together. Encrypt versioned copies off-host with restricted access and separately managed keys. Never copy an active writable SQLite file as if it were a release image. Use SQLite online backup for any future mutable data.

Restore to a separate directory. Verify the manifest digest, file list and hashes. To repeat full parity from the **matching source checkout** in `backend/`, set `RESTORED_DB` to the absolute restored file and run in the build environment.

```sh
python -B - <<'PY'
import os
from pathlib import Path
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session
from app.database import create_database_engine
from app.release_catalog import load_catalog, verify_release

path = Path(os.environ["RESTORED_DB"]).resolve(strict=True)
engine = create_database_engine(URL.create("sqlite", database=path.as_uri(),
    query={"mode": "ro", "immutable": "1", "uri": "true"}))
with Session(engine) as session:
    verify_release(session, load_catalog(Path("catalog/problems")))
engine.dispose()
PY
```

Recreate the runtime environment, repeat the private loopback checks and restore traffic only after readiness passes. For rollback, drain traffic, restore the previous version pointer and matching digest/settings, restart and repeat the checks. Avoid overwriting a running immutable SQLite file. For an AI incident, block the three AI paths at ingress, set `LEETCOACH_LLM_PROVIDER=off`, remove provider credentials, restart and confirm static reads plus `AI_DISABLED`.

## Owner decisions and outstanding gates

- Select hosting, private network/access control, DNS/TLS, extension distribution and stable ID. Review privacy, consent, cache retention and third-party notices before enrolling testers.
- Approve backup storage, key custody, retention, recovery targets and on-call recipient. Rehearse encrypted off-host recovery. The proposed one-hour recovery target still needs a hosted exercise.
- Configure alerts for readiness loss, sustained 5xx, latency, worker saturation and unexpected AI usage. Separate deliberate `AI_DISABLED` responses from outages. Rehearse a failed release and delivery of a synthetic budget alert on the chosen monitoring service.
- Before any billable access, complete P0-06 shared admission, rate, token and spend limits across restarts, approve provider terms/model and budget, and authorize a separate live quality evaluation. Worker concurrency and CORS do not enforce a spend ceiling. No hosted load, live answer quality, real browser, public release or external alert delivery was tested here.
