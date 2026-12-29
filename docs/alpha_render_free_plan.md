# LeetCoach Alpha at $0 per month

**Owner decision brief · 29 December 2026 UTC · 5–10 invited testers · planning only**

**Historical proposal.** The approved anonymous Alpha has no invitations, login or VPN requirement. Follow the [AI-off deployment checklist](alpha_render_deployment_checklist.md) for current settings.

## Recommendation

**Conditional go for a 30-day preview.** Start with five testers on one Render Free web service. Keep all 1,005 problems in the existing read-only SQLite release. Put only the AI quota ledger on Neon Free Postgres. Issue one revocable invitation per tester. Use Groq Free if the account and model qualify. Expand to ten after observing actual cold starts and throttling. No VPN, custom domain, additional login service or paid compute is required for this design.

**Do not launch the current build on Render as-is.** The release catalog already works with disposable storage. The writable SQLite quota ledger and the assumption of a private reverse proxy do not. Losing the ledger restores spent allowances. An extension ID and CORS cannot protect an internet-facing API. Both gaps need work before inviting anyone.

This is a $0 **recurring target**, with interruptions accepted instead of overages. It cannot guarantee always-available AI, a hard zero invoice on a metered account, or zero engineering effort. Render explicitly advises against production use of its free instances. If a one-minute first visit would invalidate the UX study, budget $7/month for always-on compute from the start. [Render Free](https://render.com/docs/free) · [FastAPI pricing](https://render.com/hosting/fastapi)

| Component | Proposed monthly bill | What the owner accepts |
| --- | ---: | --- |
| Render Hobby + one Free service, managed HTTPS | $0 | Publicly reachable ingress, idle sleep, limited CPU, possible suspension |
| Neon Free, one project for quota transactions | $0 | Additional processor, short recovery history, AI stops if storage is unavailable |
| Dedicated Groq Free organization, if eligible | $0 | Shared limits, occasional denials, no automatic paid fallback |
| Manual invites and Private Chrome Web Store distribution | $0 recurring | Owner handles issuance and revocation. A new Chrome publisher costs **$5 once**. [Registration](https://developer.chrome.com/blog/cws-role-expansion-developer-dashboard) |

Use only free accounts with verified stop-on-exhaustion behavior. If a card, a paid plan or unbounded overage exposure is required, pause for owner approval. A new publisher makes the first month at least $5 through the recommended distribution channel. Taxes, owner time and any optional services are excluded.

## What goes where

```text
Chrome extension after consent → HTTPS at <service>.onrender.com
  → FastAPI invitation gate and traffic limits
      ├─ Catalog, Practice, editorial coaching → immutable SQLite in image
      ├─ Ordinary availability → local settings, no DB wake or model call
      └─ Explicit AI action → reserve in Neon → Groq → settle in Neon
Browser only → preferences, learning state, previously accepted guidance
```

Static reads need neither Neon nor Groq. If Render itself is down, new problem lookups also fail. Keep existing saved guidance intact and explain the outage. Do not promise offline access to the entire catalog.

### Render fit and operating limits

| Verified condition | Effect on this Alpha |
| --- | --- |
| [Free compute](https://render.com/docs/compute-plans) gives 0.1 CPU and 512 MB RAM. [Free services](https://render.com/docs/free) sleep after 15 idle minutes and take about a minute to return. | Use one Uvicorn worker, no reload, one in-flight AI call. Benchmark import time, startup integrity checks, validation CPU and peak memory. A small catalog file alone does not establish fit. |
| Local changes disappear on sleep, restart or deploy. No persistent disk, shell or one-off jobs on Free. [Service restrictions](https://render.com/docs/free) | Bake the catalog into the release. Perform ledger initialization and recovery with separate operator tooling. Never put quota state, new credentials or a writable catalog in the container filesystem. |
| 750 running hours per workspace per month. 31 days consume 744 hours for one continuously running instance. [Free allowances](https://render.com/docs/free) | Dedicate the workspace to one service. No second preview service, external pingers or artificial keep-alives. Exhaustion suspends service until reset. |
| Hobby includes [5 GB outbound](https://render.com/docs/outbound-bandwidth) and [500 standard build minutes](https://render.com/docs/build-pipeline) monthly. Additional usage costs [$0.15/GB and $5/1,000 standard minutes](https://render.com/hosting/static-sites). | Prefer no payment method where permitted. Without one, exceeding transfer suspends service and exhausting build minutes blocks new builds. Build limits alone do not cap bandwidth costs. Use manual releases and check usage weekly. |
| Render may suspend Free services for unusually high outbound connections/traffic to external databases and APIs. No numeric safe threshold is promised. [Service-initiated traffic](https://render.com/docs/free) | 300 openings at an assumed 100 KB of outgoing data each are about 30 MB before polling, TLS, database traffic and abuse. Measure both directions by provider. Uninvited traffic can still wake a public service. Low expected usage offers no guarantee. |

**Build once.** Use the [release builder](../backend/deploy/build.sh) in an isolated CPython 3.14 Linux x86-64 build with the hash-locked dependencies. Package only the allowlisted runtime and verified catalog in a private, non-root image. Exclude local databases, .env files, drafts, backups and build credentials from the build context. Keep secrets in runtime settings. Pin the release digest independently of the running image. Never rebuild the database during a wake.

Keep [beta mode](../backend/app/runtime.py), [immutable SQLite](../backend/app/database.py) and the [release gate](../backend/app/beta.py). Require revision 0003, expected SHA-256, integrity and foreign keys, **1,005 problems, 1,400 approaches, 4,020 language templates**, one primary per problem and no journal sidecars. Fail startup on a bad artifact. Keep the development database separate. Serve on `0.0.0.0:$PORT` with access logging and automatic proxy-header trust disabled. Use Render's [HTTPS hostname](https://render.com/docs/web-services) and [TCP health check](https://render.com/docs/health-checks). Block external access to `/ready` and `/health`. A successful TCP connection alone cannot certify catalog health.

### Cold starts people can understand

The [availability hook](../src/hooks/useAiAvailability.ts) currently times out at five seconds and checks every 60 seconds when visible, or 15 seconds while off or quota-limited. The [hint](../src/api/approachHints.ts) and [bundle](../src/api/guidanceBundle.ts) requests have 25- and 35-second deadlines. An idle open panel could keep the service awake. Repeated quota reads could also keep Neon awake.

1. After consent and invite entry, use a single shared, authenticated, slug-free `GET /api/ai/availability` on first use or after extended inactivity. Show “Starting LeetCoach. The first visit can take about a minute.” Allow a bounded 90-second wake window. Check status, JSON shape and release headers. Treat a hosting HTML page as startup, never as valid data.
2. Retry only safe reads with backoff and jitter inside that window. Respect Retry-After, stop on denial or consent loss, cancel stale problem requests and offer manual retry. Keep cached answers hidden until explicitly requested. Never retry a generation automatically, including today's billable GET hint routes. If a Generate click finds a sleeping service, warm it and ask for an explicit click once ready.
3. Stop periodic checks when the panel is hidden or inactive for a few minutes. Refresh on focus, meaningful activity or manual check. Keep early quota recovery for active users with coalesced, backed-off `?quota=true` reads only after denial. Never poll the ledger for ordinary health. Keep separate bounded connection, provider and settlement deadlines. Test a cold Neon wake within the client time budget.

## Durable quota accounting

**Use Neon for the small ledger only.** This is the main engineering cost of free hosting. The [current ledger](../backend/app/cost_control.py) requires an absolute SQLite path, uses `BEGIN IMMEDIATE`, and reserves worst-case usage before each provider call. A connection-string substitution or periodic snapshot to object storage would leave gaps.

| Free option | Current terms and decision |
| --- | --- |
| [Neon Free](https://neon.com/pricing) | 100 CU-hours per project/month, 1 GB Postgres and 5 GB egress. Idle compute scales to zero after five minutes. Restore window up to six hours or 1 GB of changes. Best fit for a few short transactional writes per user session. [Plan details](https://neon.com/docs/introduction/plans) |
| [Supabase Free](https://supabase.com/pricing) | 500 MB database, 5 GB egress, two active projects, idle projects paused after a week. Good second choice with the same SQL design if an owner can resume it after breaks. |
| [Turso Free](https://turso.tech/pricing) | 5 GB storage, 500 million rows read and 10 million written monthly. Remote SQLite compatibility is appealing, but Python's file-based sqlite3 calls still need replacement. Prove atomic writer behavior and timeout recovery before considering it. |
| [Render Free Postgres and Key Value](https://render.com/docs/free) | Postgres expires after 30 days and lacks backups. Free Key Value loses state on restart. Neither is appropriate for a budget that must survive a restart or an extended Alpha. |

**Compute matters more than rows.** Assuming 0.25 CU, 300 separate ten-minute active sessions plus five idle minutes each would consume 18.75 CU-hours. At the same size, continuous polling for a 31-day month would use 186 CU-hours. These are scenarios, not measured usage. Co-locate regions where available, close idle connections and monitor compute. At 80% of allowance, investigate and pause AI if needed. Do not silently open another project to reset limits.

### Minimum implementation before AI is enabled

- Add a dedicated ledger DSN to [runtime configuration](../backend/app/runtime.py), separate from the catalog URL. Keep the current SQLite ledger for single-host deployments. Add a pinned Postgres driver, verified TLS, least-privilege credentials and bounded connection/lock timeouts. Initialize schema, stable secret and control row once out of band. Refuse missing or unexpected ledger identity. A down ledger must leave the catalog accessible.
- Keep the [existing cost-control semantics](prelaunch_cost_control_report.md). For each mutation, lock the singleton control row with [SELECT FOR UPDATE](https://www.postgresql.org/docs/current/explicit-locking.html) in a short transaction, then inspect current counters under Read Committed. Use database UTC time. Check global, invite, network and daily-install limits, cooldown, duplicate in-flight request and concurrency. Commit a unique pending reservation before contacting Groq. No lock spans model generation.
- Settle that attempt once under the same writer discipline. Charge measured usage even on rejected outputs. Missing metering keeps the full reservation. An overrun pauses AI. After a crash or uncertain commit, never issue or replay an unconfirmed call. Preserve pending charges and slots until the owner pauses and drains workers and reconciles them. No ephemeral fallback, fresh ledger on restart or automatic refund. Make pause/status/recover available through operator-only commands.
- Preserve keyed digests, minimal counters and pruning. Clear request digests at settlement. No raw IPs, invite codes, browsing paths, prompts or generated answers in accounting. Test key rotation without resetting budgets. Treat a restore as a possible rollback of spent quota. Keep AI disabled until reconciled or until a verified new UTC window after all old workers have drained. Avoid long-lived exports of tester data.

## No-VPN invitations and privacy

For five to ten people, **send one random 32-byte bearer credential per tester over a private channel**. The enrolled extension prompts after consent and remembers it only in [Chrome session storage](https://developer.chrome.com/docs/extensions/reference/api/storage). Users paste it again after a browser restart or extension update. It is reusable until expiry, shareable if leaked and individually revocable. No email service, account database or VPN client. Never embed a common key in the extension.

1. Store only credential hashes, opaque invite IDs and expirations in restricted server configuration. Keep the contact mapping separately with the owner. Verify a single bounded Authorization header in constant time before serving **any** app data. Rate-limit invalid attempts. Allow strictly scoped CORS preflight without data. Reject missing credentials even on requests with no Origin. Validate the exact extension origin when present. Add Authorization to the [beta CORS allowlist](../backend/app/beta.py). [OWASP guidance](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html)
2. Remove an invite and replace/drain all old service instances to revoke. Test the old token and ensure a rollback cannot revive it. This takes a configuration rollout. If immediate revocation or identity assurance is required, reconsider a managed identity service. Do not turn Neon into an online dependency for every catalog request by accident.
3. Keep the current [consent gate](../src/privacy.ts) ahead of tab detection and network traffic. Scope credentials to the fixed HTTPS destination, omit cookies, block redirects and keep tokens out of URLs, crash reports, analytics and synced storage. Clear on sign-out, revoke or delete and cancel outstanding work. Remote revocation denies future traffic but cannot erase saved local guidance. Preserve local retention and deletion controls. No editor code is collected.
4. Treat the stable invite as a new pseudonymous identifier. Use a separate daily keyed invite digest for quota enforcement alongside the existing daily install handle. Do not trust arbitrary forwarding headers. The current single trusted X-Real-IP peer assumption needs verification on Render. Until a trusted hop is proven, use a conservative shared network bucket plus invite, install and global limits. Test the shared cap for fairness. Never grant extra quota because a client changes a header.
5. Re-consent for changed recipients and origin. Update [privacy](privacy_policy_draft.md) and [Store disclosures](chrome_web_store_disclosure_draft.md) before distribution. Render terminates TLS and may see paths containing slugs. Hobby retains service logs for seven days. Lack of dashboard request logs does not establish zero platform retention. Confirm proxy, database, backup and invitation retention and deletion. If paths cannot be protected, move slug-bearing requests to fixed paths with redacted bodies or change host before inviting users. [Render logging](https://render.com/docs/logging) · [Groq data controls](https://console.groq.com/docs/your-data)

Use [Private Chrome Web Store visibility](https://developer.chrome.com/docs/webstore/cws-dashboard-distribution) for named Google accounts and give reviewers a separately revocable [test credential](https://developer.chrome.com/docs/webstore/cws-dashboard-test-instructions). Unlisted links can be forwarded. Store visibility alone cannot secure direct API calls. Keep [unpacked installation](https://developer.chrome.com/docs/extensions/how-to/distribute) to trusted development testing.

## Can Groq Free serve ten testers?

**Likely enough daily capacity for light, staggered practice. Simultaneous use is the risk.** The published Free limits for `openai/gpt-oss-120b` are 10 requests/minute, 100/day, 8,000 tokens/minute and 200,000/day at organization level. Confirm the actual account, model and terms before activation. [Groq limits](https://console.groq.com/docs/rate-limits) · [Billing](https://console.groq.com/docs/billing-faqs)

The [earlier 40-bundle sample](../backend/catalog_40_policy9_live_quality_report.md) averaged 706 input and 1,928 output tokens. This is a planning proxy for the larger catalog. Assume each active tester requests two hint sets at 1,000 input and 300 output tokens each and one linked bundle daily, on 15 days a month. Revealing cached levels and the matching full answer adds no calls.

| Testers | Calls on a shared active day | Tokens that day | Approx. tokens/month | Illustrative paid AI/month |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 15 | 26,170 | 392,550 | $0.20 |
| 10 | 30 | 52,340 | 785,100 | $0.40 |

Paid estimates use [$0.33 input and $0.71 output per million tokens](https://console.groq.com/docs/models), without cache discounts. Adding 25% more attempts at the same mix brings ten testers to about $0.50/month. Real prompts, reasoning, failures and regeneration vary. The estimates do not cap an invoice.

Three average bundles in a minute consume about 7,900 tokens. The [10,000-token linked completion ceiling](../backend/app/llm/base.py) alone exceeds the published minute allowance. That comparison does not prove every request will be rejected. **Do not promise reliable linked generation until a separately authorized model check confirms how the actual organization handles maximums and representative prompts.** Avoid silently shrinking the cap or splitting Policy 9. If qualification fails, keep AI off or seek approval for paid inference. Paid hosting cannot fix provider throttling.

**Proposed starting controls for owner approval**

- Use a dedicated Free organization with no paid upgrade. Start with AI off. For an authorized AI trial, allow one global call in flight, three attempts/minute globally, one/minute per invite, up to four hint sets and two linked requests per invite per UTC day. Count failed attempts. Respect provider cooldowns. Three calls can still exceed the token limit.
- Suggest 150,000 tokens and $0.10 equivalent daily globally, 30,000 tokens and $0.02 equivalent per invite. Retain positive conservative prices even on Free. With an illustrative 8,000 input ceiling, reserve 9,500 tokens per hint set or 18,000 per bundle until settlement. Reconfirm the input bound against [offline guard measurements](prelaunch_cost_control_report.md) and provider framing. A large pending call can temporarily exhaust an allowance. These are independent ceilings, not guaranteed entitlements.
- Keep both hint routes and linked generation behind mandatory admission. Guard repeat delivery with a per-action nonce and consider POST for billable hints before public ingress. Preserve previous usable content on failure, show the cause, honor cooldowns and keep static coaching available. No automatic fallback to paid services, mocks or retries. Never execute generated programs on the host.
- If separately approved later, $0.10/day authorizes up to $3.10 for 31 days under the configured assumptions. Use [provider spending limits](https://console.groq.com/docs/spend-limits) as an additional paid safeguard. Their reporting can lag 10–15 minutes.

## Alternatives and exit path

| Choice | When it wins | Cost or operational trade-off |
| --- | --- | --- |
| [Koyeb Free](https://www.koyeb.com/docs/reference/instances) | More sessions resume inside its one-hour idle interval. | Same 512 MB and 0.1 vCPU, one free instance, limited regions, no persistent volume. Still needs a remote ledger. Verify free registration and [billing](https://www.koyeb.com/docs/faqs/pricing) first. |
| [Oracle Always Free AMD Micro](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm) | Strongest $0 alternative for an owner who already has capacity and can administer Linux. A 1 GB x86 VM with persistent block storage can retain the current SQLite ledger. | Confirm regional availability and free allowances. Idle reclamation is a real risk for this cohort. Owner handles patching, ingress, DNS, TLS, backups and recovery. Invitation controls are still required. |
| [Render paid compute](https://render.com/hosting/apis) + Neon Free | Cold starts distort feedback, free hosting is suspended or latency exceeds the agreed threshold. | $7/month buys 0.5 CPU and the same 512 MB. Upgrade the same service, retain hostname, image, secrets, ledger, budgets and consent scope if unchanged. No database copy. With modeled paid AI, about **$7.40/month** for ten. |
| [Render paid + persistent disk](https://render.com/pricing) | Best engineering shortcut **before** implementing Postgres if spending is acceptable. Retain the existing SQLite ledger on a mounted disk. | $7 plus $0.25/GB monthly at listed rates. Confirm disk size at checkout. [Single-instance and deployment restrictions](https://render.com/docs/disks) apply. Use SQLite-consistent backups. Requires the same invitation and privacy work. |

Upgrade the constrained component only. If 512 MB is the problem, the $7 tier will not fix it. [1 CPU and 2 GB costs $25/month](https://render.com/hosting/fastapi). If Neon compute is the issue, fix polling first, then compare [Launch](https://neon.com/docs/introduction/plans) at $0.106/CU-hour plus $0.35/GB-month and applicable history or transfer charges. Avoid switching ledgers mid-day. If a move is unavoidable, pause, drain, reconcile, back up, transfer all control and accounting state, compare counters and fence the previous writer before enabling the new one.

## Release sequence and decision gates

1. **Owner clearance.** Approve best-effort service, cohort, region, reporting contact, maximum allowable charge, retention, invite lifetime and one-time Store fee if needed. The [content rights audit](prelaunch_content_rights_audit.md) remains open. Confirm the basis for third-party hosting, tester distribution and model processing. Check [Groq eligibility and end-user terms](https://console.groq.com/docs/legal/services-agreement), including the consumer-use restriction, and [LeetCode terms](https://leetcode.com/terms/). A free private trial does not establish permission.
2. **Offline implementation.** Add the invite boundary, privacy notice and session handling, cold-wake logic, deployment image and Postgres adapter. Run existing regression suites and both builds. Test absent, expired, revoked and replayed credentials, missing Origin, forged proxy headers, consent withdrawal, redaction and no accidental model requests. Race two workers for the last allowance against disposable Postgres. Simulate connection loss before and after reservation, restart, midnight rollover, duplicate settlement and restore. Require zero unmetered calls.
3. **Private rehearsal after separate authorization.** Use the [release procedure](prelaunch_deployment_readiness_report.md) with the hosting changes above. Bind the verified extension ID and `LEETCOACH_API_ORIGIN=https://<service>.onrender.com` for `npm run build:beta`. Test from the real extension with AI off. Check ten panels, actual sleep/wake, response headers, blocked health paths, catalog integrity, consent, rollback and service logs. Use simulated provider delays offline. Keep credentials out of build output.
4. **Go from five to ten** only after the owner authorizes AI qualification and the above checks pass. Suggested thresholds are first usable coaching within 90 seconds on at least 9 of 10 cold trials, warm static p95 under two seconds, peak memory below 80%, no lost reservations and no secret or path leakage. Review aggregate denials and spending after one week. If the limits distort learning, pause enrollment and choose the corresponding fallback. Roll back to the prior verified image with the same external ledger and current invite list. Keep AI off on any accounting uncertainty.

**Scope of evidence.** Repository inspection at `48c7ede` and official public documentation only. Recheck account-specific quotas and checkout terms before any rollout. No infrastructure was provisioned, builds run, credentials accessed, model requests made or tester data transmitted for this assessment. No deployment or purchase is authorized by this plan.
