# Runtime AI safety and reliability · P0-07 and P0-08

The approved [core correctness milestone](prelaunch_core_correctness_report.md) was verified and pushed to `origin/master` as `9128258b96162e2a8feef0d5125ac234ad3595dd` first. The runtime work below is local for PM review. The 1,005-problem catalog and both SQLite files are unchanged.

## Decision and behavior

The API never compiles or runs generated code. It reports **NOT_RUN** for execution. If verification supplies a failure, the entire linked generation is withheld. Keeping even the new starters would break their relationship to a previously usable answer.

| Event | API and extension behavior |
| --- | --- |
| Successful linked response | One Policy 9 request, one generation ID, three starter levels and the matching answer. The answer still requires an explicit click. Review notes distinguish AI uncertainty, skipped execution and scoped teaching warnings. |
| Failed fixture | HTTP 502 with `CORRECTNESS_FIXTURE_FAILED` and no generated content. Unknown or malformed verdicts are rejected. A future PASS can only refer to the cases actually tested. |
| Invalid response or concrete unfinished answer | Reject the bundle. Examples include signature changes, parse errors, absent required bodies and explicit unimplemented exceptions. Comments suggesting unfinished work, possible empty fallback returns and progression heuristics remain warnings. Incomplete starters are expected. |
| Throttling or outage | 429 or 503. The panel displays local retry time, disables the affected request controls during cooldown and never sends a timed retry. Numeric provider delays from 1 through 86,400 seconds are passed through. Fallback waits are 60 and 30 seconds respectively. The panel also accepts HTTP-date delays from a gateway. |
| Timeout or cancellation | Provider timeouts map to 504. The extension bounds the full fetch and body wait at 25 seconds for hints and 35 seconds for guidance. Late results cannot satisfy a timed-out request. Switching languages invalidates pending disclosure for the previous choice. |
| Failed refresh | A previous successful bundle or hint batch remains usable. First failures do not promise saved guidance. An explicit offline response cannot replace a linked bundle or AI hints. Static approaches, Thinking Process, Recognition Signals and Practice use independent reads. |

## Implementation

- [API](../backend/app/main.py) and [validator](../backend/app/llm/linked_guidance.py) retain Python AST, Java, C++ and JavaScript Tree-sitter parsing, interface validation and source limits. External syntax checking is disclosed as skipped for non-Python submissions. Offline compiler and WSL fixture operations moved to [evaluation](../backend/evaluation/offline_checks.py). No runtime setting or missing-tool fallback enables them on FastAPI. Offline compiler launches use an environment allowlist. The moved checker discards diagnostics, bounds waiting and cleans temporary files. Offline tooling is for development and has no production isolation certification.
- The [Groq adapter](../backend/app/llm/groq_provider.py) requires a normal finish for hints and linked guidance. Hints now have a 1,500 completion-token limit and 12,000-character response limit. Guidance retains its 10,000-token limit. The request-local observer receives available token counts, latency, size and finish reason without code. SDK timeouts remain 20 and 30 seconds with zero retries. Coach releases its database connection before waiting on the provider.
- Choose `LEETCOACH_LLM_PROVIDER=mock` explicitly for offline development or configure `groq`. Missing or invalid provider configuration leaves static reads available and returns 503 for Coach AI calls. Hint responses add `isAiGenerated`. Earlier saved hints without provenance are identified as source unknown. The existing short generic teaching nudges can still replace overlong or revealing individual hints. These are distinct from substituting the mock provider on failure.
- The [shared client](../src/api/aiRequest.ts) uses local error messages and ignores raw response details except known reason codes. [Bundle normalization](../src/api/guidanceBundle.ts) runs at fetch and [hydration](../src/coachWorkspaceStorage.ts). It rejects historical FAIL and failed-fixture warnings even under Policy 9. Invalid entries are dropped individually. Offline bundles and marked mock hints are excluded on restore. Valid preferences and other languages survive. Server failure no longer sets the starter disclosure flag.

## Evidence

| Check | Observed result |
| --- | --- |
| Backend | 183/183 passed across all 38 test modules. Five disjoint unittest groups ran 62, 5, 5, 7 and 104 tests in 318.8 seconds of wall time. All five exited zero. |
| Submission interface regression | The initial run found 28 mixed Java/C++ probes where replacing the throw still left required void methods empty. The original body-only mutation now goes directly through the interface gate. A separate probe also fills empty void methods for the Full Solution gate. Tests retain 4,020 positive and 4,020 negative interface cases and separately distinguish empty constructors from empty required mutators. |
| Safety and failure paths | A subprocess trap covers default API behavior on all four languages. Offline compiler timeout tests inspect the environment, bounded diagnostics and cleanup. Fake providers exercise PASS, FAIL, NOT_RUN, invalid verdicts, unfinished answers, 429, 503, 504, truncation, missing finish reasons, usage and continued static reads. |
| Frontend | 115/115 tests across six files passed with `npm.cmd test`. `npm.cmd run build` passed. New tests exercise stalled bodies, stale completion, explicit retry, preserved hints and answers, source changes and corrupt caches. The first cooldown test caught the same error appearing in two sections. Only the initiating section now reports the failure while both share the cooldown. |
| Workspace remount | The Practice tab can be restored before analysis resolves. The old synchronous assertion could run before the selected approach rendered. The test now holds the analysis promise, switches back to Coach, then resolves analysis and waits for the selected approach before checking hidden sections and hint reuse. It passed in the full suite and three additional standalone runs. |
| Repository | The approved commit was verified against remote master. `git diff --check` passed. SHA-256 hashes of the release and development databases matched their pre-work values. No database, credential, build output or local evaluation artifacts were staged. |

The backend rerun used a disposable copy of the verified release per process, explicit mock mode and a blank provider key. The historical evaluation harness exercises simulated live flags against test doubles. The [core report](prelaunch_core_correctness_report.md) includes the equivalent single-process offline test commands.

## Limits and PM decisions

1. Parser checks do not type-check, prove termination or catch every wrong algorithm. No live Groq or new generated-answer quality run was performed. The [audit](launch_readiness_audit.md) still calls for a separate quality evaluation. Before enabling online execution, decide whether to fund and qualify a separate sandbox. Keep out-of-contract robustness probes distinct from valid-input failures.
2. The panel deadline cannot guarantee cancellation of upstream work or prevent provider billing. Local cooldowns are usability controls. Shared admission, token and cost ceilings, overload protection, credential and host configuration, legacy route restrictions and operational monitoring remain deployment work. Validate the hint token budget against real completion data before launch.
3. The linked answer still travels with Starter Code. Hiding it controls display only. The storage key and policy version are unchanged. Old unflagged wrong answers cannot be identified from cache metadata. Model and catalog revision namespacing, retention, quota management and clear-all remain separate work. Test a packaged extension against the intended host before distribution.
