# LeetCoach anonymous Alpha implementation

**Offline engineering and local Docker verification · PM approved**

The owner selected Render Free, Neon Free and Groq Free for 5–10 friends. The API will be public. This supersedes the invitation and VPN proposals in the [hosting plan](alpha_render_free_plan.md). No accounts, invite codes, email list, login service or access secrets in the extension. Giving a build to friends limits intended distribution only. Anyone who knows the endpoint can send direct requests.

## What changed

- [Dockerfile](../backend/Dockerfile), [build context](../backend/.dockerignore) and [release builder](../backend/deploy/build.sh) use the locked Linux x86-64 Python 3.14 environment. The release runs non-root with one worker, no reload, access log or automatic forwarding-header trust. The catalog stays local to the image in read-only immutable SQLite. It is never seeded during wake. The hosted runtime refuses invalid release identity, counts, journal sidecars or integrity. An off installation needs neither a database credential nor a model key.
- [Runtime configuration](../backend/app/runtime.py) and [ingress](../backend/app/beta.py) add a Render profile inside beta. Development and private SQLite deployments remain available. Public routes are restricted by path, method, query, body length, daily ID and action header where applicable. Health, readiness, legacy generation, docs and GET-based billable hints are inaccessible on that profile. CORS restricts supplied origins to the configured Chrome ID. CORS and request identifiers confer no authentication.
- [Extension requests](../src/api/serviceWake.ts) share a slug-free availability check after consent, including after 12 minutes without a successful wake confirmation. A slow initial lookup changes the existing loading line after four seconds to the owner's approved wording. The wake window is 90 seconds. Only the probe retries transport failures, temporary gateway errors or a hosting HTML interstitial. It backs off with jitter and respects Retry-After. JSON mode and release headers must match. Navigation cancels stale consumers and the last cancellation stops the probe. Static requests have a separate 15-second deadline. Billable requests are sent once on explicit action with an additional 10 seconds of hosted transport allowance. Failure leaves previous accepted guidance intact.
- [Availability](../src/hooks/useAiAvailability.ts) pauses periodic traffic after three idle minutes and when the panel is hidden. Focus and activity resume checks. Routine status reads do not open PostgreSQL or invoke Groq. Quota recovery backs off to minute checks after the initial faster checks. AI status describes configured mode. A failed meter or provider call can still block generation. No automatic generation on recovery.
- [Shared accounting](../backend/app/cost_control.py) and the [PostgreSQL adapter](../backend/app/postgres_ledger.py) use a dedicated database and short transactions. PostgreSQL locks the singleton control row before checking current usage, reading database time and reserving the worst-case call. All writers, including operators, serialize there. The transaction commits before dispatch. A separate connection slot is reserved for settlement. No lock or connection is held over inference. Each transaction checks the pinned ledger identity. Failed verification, reservation, settlement or connectivity never falls back to local accounting.
- A random per-action digest prevents duplicate spending for the lifetime of the attempt row, even across worker restarts. A separate keyed request fingerprint limits in-flight duplicates across both hint paths. Metered rejection consumes its reported usage. Unknown usage retains the maximum. Unconfirmed settlement leaves a possible full reservation and occupied slot for reconciliation. A provider 429 sets a shared cooldown. No inline retries. Policy 9 stays linked and hidden until deliberate disclosure. Generated programs remain unexecuted on the API host.

## Anonymous budget and privacy limits

The [example settings](../backend/deploy/render.env.example) are conservative starting ceilings. AI is off by default. No code selects or upgrades a paid plan.

| Scope | Limits in this configuration |
| --- | --- |
| Worker ingress per fixed minute | 180 catalog/related, 90 status, 24 quota, 20 generation requests. Up to four quota and four generation requests per daily handle before admission. |
| Global durable admission | One pending attempt, three per rolling minute, 60 per UTC day, 150,000 daily tokens and 100,000 microUSD per day at shadow prices. |
| Per random daily installation handle, Alpha target | Two per rolling minute, four hint sets and two linked bundles per UTC day, 30,000 tokens and 20,000 microUSD daily. |
| Hosted token reservations, local candidate | 1,600 input plus 1,500 hint or 4,096–6,000 linked completion tokens. The ledger checks the previous minute plus the new reservation before dispatch. See [limits and trial evidence](alpha_limits_and_guidance.md). |

The original Docker rehearsal used an 8,000-token input reservation and a separate 10,000-token linked cap. The [Groq preparation report](alpha_groq_preparation.md) supersedes those settings for hosted generation. Shared organization traffic, provider accounting and framing can still affect the [Free allowance](https://console.groq.com/docs/rate-limits). The spending ceiling is an internal estimate. Stay on Free plans.

- No verified client IP chain was available offline. Render mode ignores spoofable forwarding headers and uses a shared network bucket with global controls plus daily installation limits. The daily handle can be reset or forged. Rotating it cannot reset the shared ledger. A determined visitor can still exhaust shared quotas, wake Render, keep Neon active or consume outbound bandwidth. The edge must handle volume attacks. Do not advertise a per-person guarantee or private service.
- The extension still checks consent before any call. No user editor code, credentials or full browser URL is transmitted. Hosting intermediaries can see IPs and URL paths. No raw addresses, installation handles, problem names, answers or prompts are stored in the ledger. The keyed generation fingerprint is cleared at settlement or drained recovery. Settled attempts older than the previous UTC day are removed on the next admission. Idle periods, backups and unresolved attempts may extend retention.
- Review the [privacy draft](privacy_policy_draft.md) and [Store disclosure draft](chrome_web_store_disclosure_draft.md). The approved consent distinguishes automatic lookups on Render from optional Groq generation and Neon quota accounting. Confirm actual recipients, processing regions, log redaction, recovery history, retention and a contact before distribution. Keep the [content rights findings](prelaunch_content_rights_audit.md) open. A public catalog endpoint expands exposure beyond the initial group.

## Setup after separate authorization

For the Oregon PostgreSQL 18 Alpha, use the [Neon setup procedure](alpha_neon_setup.md) in place of steps 3–4. It calls the same initializer once, starts paused and narrows updates on attempts to the columns used by the worker. Do not run both procedures.

1. Confirm the host region, extension ID and exact HTTPS origin. Use a dedicated Hobby workspace with one Free web service and no automatic deploys. Confirm actual billing, build and transfer controls, including what happens on exhaustion. Avoid a payment method where permitted. Stop if the account cannot meet the owner's billing constraint. Free service is interruptible. [Render Free limits](https://render.com/docs/free)
2. Build from the `backend/` Docker context for linux/amd64. Inspect only the verified release, capture its catalog hash from the independently trusted build and pin the exact image and digest for deployment. Inject the real `LEETCOACH_RELEASE_SHA256` and `LEETCOACH_EXTENSION_ID` through service settings. Never copy the developer database. Leave AI off. Use the assigned PORT and TCP health check. The image verifies SHA256SUMS and the application verifies the catalog against the external digest. Rehearse actual startup, service replacement, rollback and ten active panels before invitations.
3. For later AI qualification only, create an empty dedicated Neon Free database in a nearby region. Use a direct, verified TLS connection string through secret environment variable `LEETCOACH_AI_POSTGRES_URL`. Use a separate database owner for initialization. From an isolated operator environment with the Linux lock installed, run `python -B -m app.postgres_ledger init` from backend. Save the returned `LEETCOACH_AI_LEDGER_SHA256` separately. Init refuses a pre-existing schema. The driver forces verify-full, system roots and channel binding. Confirm this against the real endpoint. [Neon secure connections](https://neon.com/docs/connect/connect-securely)
4. Use a dedicated non-owner application role without schema creation or administrative rights. Grant database CONNECT and only the following permissions on the initialized schema. The role name below is illustrative. Keep owner credentials off Render. Keep the operator URL and application URL separate.

```sql
GRANT USAGE ON SCHEMA leetcoach TO leetcoach_app;
GRANT SELECT, UPDATE (failures, paused, retry_at, last_seen)
    ON leetcoach.control TO leetcoach_app;
GRANT SELECT, INSERT, UPDATE, DELETE ON leetcoach.attempts TO leetcoach_app;
GRANT USAGE ON ALL SEQUENCES IN SCHEMA leetcoach TO leetcoach_app;
```

5. Confirm a dedicated Groq Free organization and owner-approved ceilings. Keep all credentials server-side. Set the application DSN, identity, limits, model and API key before changing the provider to groq. There is no API-based tier verification. Require owner confirmation of plan and overage behavior. Test provider throttle, cold connections and organization eligibility under a separate authorization. No live inference was performed here.
6. Build the extension with `LEETCOACH_API_ORIGIN=https://<service>.onrender.com` and `npm run build:beta` from the repository root. This fixes the manifest and connection policy to a single HTTPS host. Check consent, denial, withdrawal, slow wake, quota recovery and deliberate disclosure using the actual Chrome build. Recheck release ID, store requirements and privacy information before sharing. The offline example hostname used in testing is a placeholder.
7. Monitor aggregate denials, provider usage, service memory, outbound transfer, build minutes and [Neon compute](https://neon.com/docs/introduction/plans). Disable AI before budgets are exhausted. Never use a keep-alive service. If costs or abuse make the free configuration untenable, pause intake and return to the owner. An always-on compute upgrade can retain the same ledger if approved later.

### Failure and recovery

- Use `python -B -m app.postgres_ledger status` from the trusted operator environment with the intended DSN and pinned identity. Pause using the same command with `pause`. If PostgreSQL is unreachable, switch the service to AI off and drain all previous workers. Never create a new ledger to unblock generation.
- A process crash can leave the single slot occupied. After stopping every old worker, verifying the pending attempts and reconciling any provider activity, run `recover-drained` while paused. It clears pending state and the in-flight key and retains the charge. Then verify status and use `resume` only when safe. Recovery cannot prove that a worker has actually drained.
- On restore, treat missing recent charges as a potential budget reset. Keep AI disabled until reconciled or a safe new UTC window after drain. An identity pin catches a different ledger but cannot distinguish an older copy of the same one. Roll back code with the current ledger and settings. Do not roll back quota history with the image.

## Verification

**200 distinct backend test cases passed across the two local environments.** No single environment exercised every optional tool. I compared the named test lists and reran the affected groups. No production or development catalog was imported or edited.

| Evidence | Result |
| --- | --- |
| Windows, isolated Python 3.13 with requirements-dev | 199 discovered, 195 passed, four opt-in PostgreSQL skips. The fifth PostgreSQL case was added during this run. The initial global Python environment had an older TestClient without the client argument. The isolated dependency set resolved that mismatch. |
| Linux x86-64, Python 3.14, locked wheels | Complete 200-case discovery included all five PostgreSQL cases. The first Linux run had three missing database-fixture errors, two missing Java compiler failures and five skips. Pointing the evaluation harness to the verified disposable catalog and providing a local JDK resolved those failures. Reruns covered evaluation (10 passed, one skip), Starter v2 (18 passed, one skip), submission interfaces (6 passed), beta (3 passed), cost controls (9 passed) and PostgreSQL (5 passed). The four remaining Linux-specific skips required Windows-to-WSL tools and passed on Windows. |
| PostgreSQL 18, private Unix socket with TCP disabled | All five integration tests passed. Eight workers racing for the final allowance produced one generation. Verified replay, handle rotation, rolling token pressure, UTC turnover, cooldown, restart, crash recovery, identity mismatch, settlement failure and continued accounting. No external database was contacted. |
| Linux release rehearsal | Two independent catalog builds produced SHA-256 `ac03759cf2c29bdbf4411ee6252a6c0d15d029b3e61c62cfbdbd4c04659bce05`. Verified 40 legacy + 965 approved, 1,400 approaches, 4,020 contexts, release checksums and locked dependencies. Use the actual future image digest at rollout. |
| Packaged FastAPI + least-privilege local Postgres + mocked SDK | A POST hint succeeded. Replaying its action with a different install handle was denied. A simulated database outage blocked a linked request before inference, ordinary availability and static Coach/Practice still worked, and quota status recovered. Exactly one mocked completion. No provider connectivity or generated-solution correctness claim. |
| Frontend | All 169 tests in 11 files passed. The first pass identified three Practice timing regressions from an extra await. Restricting startup checks to release builds restored synchronous local request initiation. Covered delayed copy, HTML startup responses, shared waits, aborts, consent, malformed responses, deadlines, idle recovery and action headers. |
| Builds and source hygiene | Standard and beta production extension builds passed, using a placeholder HTTPS origin for beta. Git whitespace check passed. No catalog, AI prompt or Policy 9 changes. |

The evaluation harness contains fake clients exercising its live-mode counters. Its test output includes simulated “real generation” counters. No live Groq call was made.

### Reproduction notes

Use disposable environments. Some evaluation tests need a populated catalog at the configured development URL. Build a fresh release first. For the optional PostgreSQL tests use a non-root Linux user, local PostgreSQL binaries on PATH and the pinned driver. Leave production secrets out of the test environment.

```sh
# Linux x86-64, CPython 3.14 virtual environment active, from repo root
python -m pip install --only-binary=:all: --require-hashes -r backend/requirements-linux.lock
work=$(mktemp -d)
(cd backend && sh deploy/build.sh "$work/release")
export LEETCOACH_DATABASE_URL="sqlite:///$work/release/catalog.db"
export LEETCOACH_LLM_PROVIDER=mock LEETCOACH_TEST_POSTGRES=1
python -B -m unittest discover -s backend/tests -v
(cd "$work/release" && sha256sum -c --quiet SHA256SUMS)
npm test
npm run build
LEETCOACH_API_ORIGIN=https://alpha-example.onrender.com npm run build:beta
git diff --check
```

## Docker Desktop verification

**29 December 2026 UTC · Local pass for an AI-off rehearsal.** [Manual Render checklist](alpha_render_deployment_checklist.md). No cloud resources, publication, live Groq calls, commits or pushes. The containers, private database, test certificates and test network were disposable. The verified image remains local as `leetcoach:render-alpha-local`.

### Release identity and startup

The native Linux catalog fingerprint above cannot be reused for this Docker build. The native builder used SQLite 3.46.1 and the image used 3.40.1. Their database files differ in storage bytes, including SQLite version metadata. I compared the schema and every row in all nine tables, including IDs and ordering. They matched exactly. Both logical SQL dumps produced `3d88fbccb5cd347c937c677e56a4afda8648b76e5b2ac2e575879942ed04092a`.

Pinned the Python 3.14 slim Bookworm base by digest in [Dockerfile](../backend/Dockerfile). Refresh the pin deliberately for security updates and reverify. The first build and uncached rebuild both produced the same release catalog and checksum manifest. Docker build checks reported no warnings.

| Artifact | SHA-256 |
| --- | --- |
| Catalog file for `LEETCOACH_RELEASE_SHA256` | `e5a2190b88ec6543420b4c8adc97dae1bece31e0a1f730ae29a38be19a3d4e06` |
| SHA256SUMS file | `041a5fdefc5f955e1d481ab22caa3dfa3cdc81553da783ac2660119ed4fab3e4` |
| Final local Docker image ID | `sha256:60db82c87eda30e25e17d5d83f3f5fd26611bc51ce0c1647d1baf91f51a6457f` |

Docker Desktop engine 29.10.2, Linux amd64, Python 3.14.11. The image ran as UID 10001, with the release command unchanged, a loopback-only published port, no added privileges, all capabilities dropped and a read-only filesystem. Cgroup v2 reported a 10,000 µs CPU quota per 100,000 µs period, a 512,000,000-byte memory cap and no swap. These approximate the [Free compute limits](https://render.com/docs/compute-plans). The initial API process was tested on port 10000, then the pinned build was tested on 10000 and 18753.

| Local observation | Result |
| --- | --- |
| Start command to first successful availability response | Initial build 8.87 s, pinned build 9.57 s, restart 9.16 s, new container on alternate port 8.76 s |
| First Two Sum analysis on the pinned build | 301 ms |
| Five waves of ten concurrent simulated clients | Each fetched a problem then its related problems. 100/100 HTTP 200 with matching slugs and single primaries. Median 695 ms, p95 1,130 ms, max 1,562 ms per request. |
| Both reads together per client | 50 pairs. Median 1,468 ms, p95 1,907 ms, max 1,908 ms |
| Peak memory during startup and HTTP exercise | 87,814,144 bytes, about 17% of the cap. No OOM events or kills. CPU throttled in 187 of 195 recorded periods, so CPU is the tighter limit. |
| Artifact verification | Integrity and foreign keys clean, revision 0003, 1,005 distinct primary problems, 1,400 approaches and 1,005 templates per language. All slug and approach keys fit route rules. Empty writable-layer diff. Wrong catalog pin prevented startup. |
| Ingress checks | Valid preflight, wrong-origin denial, hidden probes/docs, missing handle and oversized body rejection, both hint paths and linked POST disabled, HTTP 429 with Retry-After on the fifth same-handle attempt, static reads still available. No tested raw identifiers or paths in application logs. |

### Isolated AI and outage exercise

A separate run used the same limited image with its FastAPI routes exercised in process through TestClient. A local PostgreSQL 18 container ran on an internal Docker network without internet access. The real operator command initialized a new ledger. A restricted worker used TLS 1.3, certificate verification and required channel binding with disposable local trust material. The Groq SDK was mocked at the integration boundary. A separate network-disabled check exercised the installed SDK with a fake HTTP transport.

- The hint and linked Policy 9 POSTs both accepted existing offline fixtures. The linked response preserved L1/L2/L3 and the matching answer, with execution status `NOT_RUN`. No generated program executed. Two synthetic 35-token charges settled. Peak memory for the AI test process was 85,585,920 bytes.
- A fresh application container kept both charges and rejected a replay from a different daily handle without a second generation. Stopping PostgreSQL blocked new inference with HTTP 503 while static analysis and related problems stayed available.
- Real [Render sleep and wake](https://render.com/docs/free), TLS ingress and proxy behavior, Neon wake latency, actual free allowances and live Groq output remain untested. Local startup excludes scheduling, image pull and provider wake time. This simulation cannot establish hosted uptime or a guaranteed zero bill.

### Approved consent and final regression checks

The [consent panel](../src/components/PrivacyPanel.tsx) names the configured API host, Render's visibility into the IP address and problem, and the limits of editor access. Groq receives catalog data only when AI is enabled and the user requests AI help. Neon holds protected identifiers and usage records for admitted generations, including attempts that later fail. A quota check can consult existing records. With AI off, neither provider is used. Existing hosted grants need fresh consent before any lookup. Declines, local development settings and saved workspaces are preserved.

- All 170 frontend tests passed, including the consent upgrade and requests blocked before opt-in. Both extension builds passed. The ID-setup build uses only `https://alpha-setup.invalid` for API connections. Rebuild with the real HTTPS origin before testing connectivity.
- The full Linux backend suite ran 200 tests with disposable PostgreSQL. 196 passed and four Windows-to-WSL sandbox checks skipped on native Linux. Those four passed separately from Windows.
- A fresh Linux build from the staged backend tree reproduced the catalog digest in the [checklist](alpha_render_deployment_checklist.md). With a read-only filesystem, 0.1 CPU and 512,000,000 bytes of memory, the local worker responded in 10.63 seconds. AI availability returned off and both Two Sum endpoints passed. No hosted deployment or live inference was tested.
