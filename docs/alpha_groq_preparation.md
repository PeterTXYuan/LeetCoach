# Groq Free Alpha release candidate

This document records the original release rehearsal. See [Alpha limits and guidance](alpha_limits_and_guidance.md) for the subsequent local proposal and trial evidence.

**Owner review requested for an AI-off release.** Keep `LEETCOACH_LLM_PROVIDER=off`, the Neon ledger paused and `GROQ_API_KEY` absent. The saved Render settings need no new variables. This work ran locally without contacting the hosted services, deploying code or generating live answers.

## Token budget

The old linked request allowed 10,000 completion tokens before counting any input. The minute check only considered previous usage. A single request could exceed the owner's confirmed 8,000 TPM allowance for `openai/gpt-oss-120b`.

| Scope | Requests per minute | Requests per day | Tokens per minute | Tokens per day |
|---|---:|---:|---:|---:|
| Groq organization, owner confirmed | 10 | 100 | 8,000 | 200,000 |
| Render Alpha, proposed settings | 3 | 60 | 8,000 | 150,000 |

The hosted ledger admits one in-flight generation. Each install has a one-request-per-minute limit and daily limits of four hint requests, two linked requests and 30,000 tokens. The $0.10 global and $0.02 client daily accounting limits use reference prices. They do not authorize spending. Keep all three services on Free with paid upgrades and overages disabled. Other use of this organization can consume capacity outside the ledger. [Groq rate limits](https://console.groq.com/docs/rate-limits)

Under the PostgreSQL control-row lock, subtract the last 60 seconds of charged tokens and 2,000 input tokens from the configured minute allowance. Hints retain their 1,500 completion limit. A linked request gets the remainder up to the existing provider cap, with a minimum of 4,096. The SDK receives exactly the reserved completion cap. The same calculation drives availability.

| Already charged in the window | Linked completion cap | Hints |
|---:|---:|---|
| 0 | 6,000 | Available |
| 1,000 | 5,000 | Available |
| 1,904 | 4,096 | Available |
| 1,905 | Wait | Available |
| 4,501 | Wait | Wait |

Other daily, client, concurrency and cooldown checks still apply. An insufficient window returns HTTP 429 with a retry delay before provider dispatch. Measured usage replaces the reservation. Missing usage retains the charge. Reported input or completion over the reservation pauses AI for investigation. The existing input byte guard remains independent. The non-hosted completion limit remains unchanged.

No prompt, model, reasoning, linked response shape, disclosure, validation or extension changes. A single call still produces all three levels and the matching answer. All 40 historical [Policy 9 samples](../backend/catalog_40_policy9_live_quality_report.md) fit the new minimum by recorded length, with a maximum of 3,222 completion tokens. This is limited sizing evidence. Long answers or reasoning can still reach the cap. Truncation rejects the bundle, preserves usable saved guidance and does not trigger a paid retry.

## Offline input audit

Measured the content of each system and user message with a temporary installation of tiktoken 0.14.0 using [OpenAI's GPT-OSS encoding](https://github.com/openai/tiktoken/blob/main/tiktoken/model.py). Provider framing and live usage remain unmeasured. The 2,000 input reservation includes 826 tokens above the largest measured content.

| Request | Pairs | Median | 95th percentile | Maximum |
|---|---:|---:|---:|---:|
| Hints | 1,400 | 618 | 754 | 1,050 |
| Python | 1,400 | 680 | 827 | 1,118 |
| Java | 1,400 | 683 | 832 | 1,117 |
| JavaScript | 1,400 | 663 | 819 | 1,174 |
| C++ | 1,400 | 695 | 841 | 1,129 |

The largest UTF-8 content size plus the 1,024 allowance was 5,798 against the configured 8,000 guard. The API context loaders independently produced the same 7,000 message pairs as the release audit by SHA-256, `fc8d13010f53b2e03a938a8d3ca8948678312280b3dd776f77a44faccbd56238`. The image build checks this digest without a runtime tokenizer. Re-measure before changing the digest, prompts, catalog or model. Reassess framing and the completion floor if the reservation changes.

For reproduction from `backend/`, point `CATALOG` at an absolute Linux path to the frozen release copy. Use the backend dependencies and the audit-only tokenizer with the encoding cached locally.

```python
import os, tiktoken
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from app.release_catalog import release_prompts, prompt_digest

enc = tiktoken.get_encoding("o200k_harmony")
engine = create_engine(f"sqlite:///file:{os.environ['CATALOG']}?mode=ro&immutable=1&uri=true")
with Session(engine) as session:
    pairs = list(release_prompts(session))
print(len(pairs), prompt_digest(pairs))
print(max(sum(len(enc.encode_ordinary(m["content"])) for m in p) for p in pairs))
print(max(sum(len(m["content"].encode()) for m in p) + 1024 for p in pairs))
```

## Verification and rollout

- The local Linux AMD64 image reproduced the SQLite SHA-256 `e5a2190b88ec6543420b4c8adc97dae1bece31e0a1f730ae29a38be19a3d4e06` for 1,005 problems, 1,400 approaches and 4,020 language templates. Under 0.1 CPU and 512 MB the AI-off app served static coaching, reported AI unavailable and rejected generation with HTTP 503.
- The PostgreSQL connection uses Python's resolved OS CA file where available, with system trust fallback, mandatory hostname verification and channel binding. A disposable PostgreSQL 18 server and restricted role accepted TLS 1.3 in the image. Wrong hostname and untrusted certificate checks both failed as required. The [Neon operator helper](alpha_neon_setup.md) stays outside the running image. No cloud ledger was initialized or changed in this pass.
- In a separate isolated container test with mocked Groq HTTP, the hints request used a 1,500 cap and the linked call received 5,000. The third request returned 429 before dispatch. The ledger settled 4,100 synthetic tokens in two attempts with no pending reservations. Generated-code execution remained disabled (`NOT_RUN`).
- The production Uvicorn entrypoint passed with networking disabled except for container loopback. Both availability checks returned AI off. Two Sum analysis and related routes passed. The hosted allowlist returned 404 for the internal `/ready` probe as intended.
- Backend regression suite, 207 tests. Linux passed 203, including 11 PostgreSQL and operator tests. All four Windows-to-WSL sandbox tests skipped under Linux passed separately from Windows. Three evaluation tests initially lacked a populated database in the isolated test checkout. The full rerun used a copy of the Docker release via `LEETCOACH_DATABASE_URL` and `LEETCOACH_TEST_POSTGRES=1`. The SQLite digest matched before and after.
- Frontend tests passed 170/170. Development and hosted beta production builds succeeded. The beta build retained the Render-only backend origin. Git whitespace checks passed. A targeted scan of pending files found no credential patterns or generated artifacts.

The candidate includes the hosted budget, provider dispatch, release prompt check, PostgreSQL TLS fix, operator helper, regression tests, roadmap and deployment guides. Keep the earlier untracked `docs/alpha_deployment_plan.md` separate.

**Approval sequence.** Review this candidate first. After separate authorization, release with AI off and check the catalog, availability and disabled routes using the [deployment checklist](alpha_render_deployment_checklist.md). That smoke test cannot establish Render-to-Neon connectivity. Before activation, confirm the account's free limits, dedicated use and retention settings. Obtain explicit approval for adding a server-only key, resuming the ledger and conducting a bounded live trial. Check provider usage, response quality, throttling and Neon settlement before opening AI to friends. Keep static coaching available if any check fails.
