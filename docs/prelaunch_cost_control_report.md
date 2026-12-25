# Private beta abuse prevention and AI cost control

**P0-06 is ready for PM review with AI off.** The approved deployment baseline is `b40fbc3019a05494fdcae572bf7f34f61c13bab0`. No operating budget or provider price was selected. No live Groq requests, hosted deployment, purchases, catalog changes or extension publication took place.

## Request and failure behavior

- With `LEETCOACH_ENV=beta`, the default provider is `off`. An explicit Groq configuration requires the model, credential and every accounting setting. Developer mode retains its existing local workflow and must never be exposed as the beta API.
- The server resolves the problem, canonical approach and language before admission. GET primary hints, GET approach hints and POST linked guidance all use the same gate, including direct calls with no Origin, install handle or extension. Legacy generation routes remain absent in beta. Regeneration goes through the same gate. Existing cached reveals and level changes make no provider call.
- The beta extension attaches a random `X-LeetCoach-Install` handle only to AI requests. It rotates daily in local storage. If storage fails the network and global limits still apply. The server independently checks each supplied handle and the observed network (IPv4 address or IPv6 /64). A user can replace an identifier or change networks. These are fairness controls. The global budget remains authoritative.
- Each network and install can have one active AI request. The global setting permits one or two. Both hint URLs resolve to the same in-flight key for the same approach. An identical concurrent request receives 429 before provider work, including across workers. There is no waiting queue, cross-user response sharing or stored generated content on the server.
- Requests over a rate, daily or concurrency limit return 429 with `Retry-After`. The side panel respects cooldowns and preserves usable content. A manual pause, unavailable meter or circuit pause returns 503. Three consecutive failed generation attempts trigger a shared 60-second cooldown. No automatic retry occurs.
- A separate per-worker flood guard uses fixed one-minute buckets for static reads and other requests, each limited to 120 per network and 1,200 overall. Health and readiness are exempt. This protects local capacity independently of the durable billable limits. Keep ingress request size, connection, timeout and traffic controls. Deliberate saturation can still overload a single host.
- AI exhaustion leaves analysis, Thinking Process, Recognition Signals and Practice available. Readiness still describes catalog health and configured mode. It does not guarantee remaining AI capacity. Policy 9 retains linked generation, deliberate disclosure, soft teaching warnings and `NOT_RUN` execution status. Generated programs never run on the beta service.

## Durable accounting

The [ledger](../backend/app/cost_control.py) is a separate local SQLite file. One short `BEGIN IMMEDIATE` transaction checks outstanding reservations, trailing 60-second counts, daily attempts by kind and daily token and spend balances, then commits the reservation. Every worker must use the same file and settings. No database lock spans provider I/O.

For a new attempt, reserve the approved model input maximum plus 1,500 completion tokens for hints or 10,000 for the linked bundle. The same constants set the SDK caps. Reject a prompt before dispatch if UTF-8 content bytes plus a 1,024 margin exceed the configured input bound. This sanity check is not a tokenizer. The operator must still use a verified upper bound including provider framing. Across the frozen catalog, 1,400 hint and 5,600 linked prompt constructions had maximum guard values of 6,044 and 5,798 respectively. Those are offline guard values, not billed token counts.

All prices and spend limits use integer micro-US dollars. One dollar equals 1,000,000 microUSD. For each reservation or measured charge, round up once using `ceil((input_tokens × input_price + output_tokens × output_price) / 1,000,000)`. The price settings are microUSD per million tokens. Use conservative prices for all billable input and output, including reasoning. No cache discount is assumed.

A second transaction settles consistent usage, including metered rejected responses. Failed calls still count against request limits. Missing, malformed or timed-out usage retains the full reservation. A measured excess over the configured bound pauses future calls and records at least the observed charge. An upstream pricing change, undisclosed fee or incorrect input bound can exceed the estimate on the call already sent. The ledger caps authorized work under the configured assumptions. Add provider-side hard limits where available and reconcile actual invoices.

Days roll over at 00:00 UTC by **admission time**. Clock rollback past the last admission pauses new work until time catches up. The ledger stores keyed digests for network, install and generation key, timestamps, kind, charge and pending state. Finished rows older than the previous UTC day are pruned on the next admission. Idle ledgers and private backups can retain them longer. Treat this data and the local HMAC secret as sensitive. No raw identifiers, prompts, generated programs or credentials are stored in the ledger.

## Operator setup and recovery

Use the [deployment runbook](prelaunch_deployment_readiness_report.md) and [settings template](../backend/deploy/beta.env.example). Keep `LEETCOACH_LLM_PROVIDER=off` until approval. The unit requests a private `StateDirectory=leetcoach`. Provision durable local storage independent of `/opt/leetcoach/current` and the immutable catalog. Do not use an ephemeral disk, network filesystem or independent per-replica copies.

Run from the installed service directory as the service user, with the release virtual environment active. Initialize **once** on a new volume before first paid use. An existing path is refused. The API opens in read/write-existing mode and never recreates missing state.

```sh
umask 077
DB=/var/lib/leetcoach/ai.db
python -B -m app.cost_control init "$DB"
python -B -m app.cost_control status "$DB"
```

| Required when enabling AI | Meaning |
| --- | --- |
| `LEETCOACH_LLM_MODEL`, `GROQ_API_KEY` | Approved model and restricted server-side credential. |
| `LEETCOACH_AI_DB` | Absolute path to that durable ledger. |
| `LEETCOACH_AI_MAX_INPUT_TOKENS` | Conservative maximum input tokens per request, including provider overhead. |
| `LEETCOACH_AI_INPUT_MICROS_PER_MILLION`, `LEETCOACH_AI_OUTPUT_MICROS_PER_MILLION` | Upper-bound prices for the approved model. |
| `LEETCOACH_AI_DAILY_TOKENS`, `LEETCOACH_AI_DAILY_MICROS` | Shared daily ceilings. |
| `LEETCOACH_AI_CLIENT_DAILY_TOKENS`, `LEETCOACH_AI_CLIENT_DAILY_MICROS` | Same ceilings per network and independently per supplied install. |
| `LEETCOACH_AI_RPM`, `LEETCOACH_AI_CLIENT_RPM` | Global and per-client attempts per rolling minute. |
| `LEETCOACH_AI_CLIENT_DAILY_HINTS`, `LEETCOACH_AI_CLIENT_DAILY_LINKED` | Per-client daily attempt limits by operation. |
| `LEETCOACH_AI_CONCURRENCY` | Global simultaneous requests, 1 or 2. |

All numerical settings are positive integers. A limit smaller than one full reservation denies that operation. Choose limits against worst-case reservations and the intended tester cohort. For private ingress, optionally set `LEETCOACH_TRUSTED_PROXY_IP` to the exact socket peer that **overwrites** `X-Real-IP` with one client IP. Other peers' headers are ignored. The service keeps Uvicorn proxy parsing disabled. Never expose the worker port or trust arbitrary forwarding chains. With a proxy and no trusted address configured, all testers behind it share the proxy bucket.

### Emergency stop

```sh
python -B -m app.cost_control pause "$DB"
python -B -m app.cost_control status "$DB"
```

Pause denies new admissions across workers. Calls already admitted can finish. For a sustained incident also block billable routes at ingress, turn the provider off, remove the key and restart. Keep AI off on any rollback to a build without these controls.

After a crash, an unclosed reservation keeps its full charge and slot. Check provider records, pause and **stop or drain every worker**. Only then use `python -B -m app.cost_control recover-drained "$DB"`. This releases pending slots without refunding charges. Once reconciled, use `python -B -m app.cost_control resume "$DB"`. Neither command resets daily consumption. If the meter is lost or suspect, keep AI off until state is reconciled or a fresh authorized billing window starts. Restoring a stale ledger mid-day could reissue spent budget.

Report and alert on denial reasons, reservation crossings at 50/80/95%, cooldowns, over-bound usage, settlement failures and stuck reservations. Thresholds reflect reservations and can repeat after settlement. Log events are local. Hosted alert delivery and provider-side controls require separate configuration.

## Offline verification

| Check | Evidence |
| --- | --- |
| Windows backend | 193 passing tests across seven isolated groups. The first run caught a helper name collision with the legacy starter endpoint. The split was corrected and all groups reran successfully. The existing Starlette TestClient transport deprecation warning remains. |
| Linux runtime | 10/10 focused tests passed using the locked Python environment. The package rebuilt with the same verified catalog digest, 1,005 problems, 1,400 approaches and 4,020 contexts. The service unit passed static verification. |
| Concurrency | Twelve threads using independent SQLite connections competed for one token allowance. Exactly one fake call ran. In a separate packaged Linux experiment, eight processes competed for one spend allowance. One succeeded and seven received 429. Also tested independent network, install, global and duplicate in-flight limits. |
| HTTP and restart | The beta app ran in separate interpreters with a fake SDK transport. Measured hints charged 35 tokens and a simulated linked timeout kept 40,000 reserved tokens. After restart all three billable paths denied a different network without an SDK call. Analysis and related routes still worked. Rejected invalid bodies, legacy routes, malformed handles and spoofed forwarding attempts. |
| Failure and recovery | Tested missing and busy SQLite, invalid usage, over-bound usage, pause, outage cooldown, minute and UTC-day rollover, token and spend exhaustion. In the packaged CLI rehearsal, recovery required a pause and reduced pending slots from one to zero while preserving 40,000 tokens and 25,000 microUSD of artificial charges. |
| Frontend | 133/133 on Windows and Linux. Local and HTTPS beta builds passed on each, with matching beta hashes. The daily handle test covers concurrent initialization, request headers, rotation, cooldown and no automatic retry. |

All numbers used for billing tests are synthetic. Reproduce with the [deployment workflow](prelaunch_deployment_readiness_report.md), the full backend and frontend suites, and the focused tests in [test_beta.py](../backend/tests/test_beta.py), [test_cost_control.py](../backend/tests/test_cost_control.py) and [betaQuota.test.ts](../tests/betaQuota.test.ts). The eight-process race, full catalog size scan and packaged recovery were additional local rehearsals.

## Remaining decisions

1. Approve model, input ceiling, prices, per-client allowances, shared daily budgets and a provider-side backstop before enabling paid work. Recheck after model or price changes. No live provider behavior or invoice reconciliation was tested.
2. Select private ingress and durable single-host storage. Test real proxy behavior and shared campus networks. Users sharing an IP can throttle one another. A distributed rollout requires one authoritative admission service or transactional store across hosts.
3. Review anonymous ID disclosure, ledger retention, backup protection and alert delivery. Exercise outages and load on the eventual host. The ledger scans recent accounting history and is intended for a small private cohort. The local rehearsals establish no hosted throughput guarantee.
