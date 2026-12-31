# Alpha Python acceptance investigation

**Recommendation for owner review** — The candidate is suitable for a gated deployment with the ledger paused, followed by a separately authorized trial. The historical evidence gives no reason to relax the submission contract. It does not measure the new prompt's live success rate.

## What the comparison measures

All five remaining failures are the five Python templates identified by the owner. Every stage of those five outputs matches the older declaration. Every stage fails the release declaration check, including Reverse Linked List after removing one extra JSON encoding layer. This is **20/20 individual signature mismatches** and five rejected bundles. No source signature was rewritten.

| Same 40 stored responses | Reconstructed historical contracts | Release contracts |
|---|---:|---:|
| Recorded [live evaluation](../backend/catalog_40_policy9_live_quality_report.md) | 34/40, Python 8/10 | No live sample |
| `7bb16c1c` and `36f669ed` gates, each | 34/40, Python 8/10 | 30/40, Python 4/10 |
| `9128258b` gate | 34/40, Python 8/10 | 30/40, Python 4/10 |
| Deployed `3d3b028` gate | 34/40, Python 8/10 | 30/40, Python 4/10 |
| Proposed gate | **40/40, Python 10/10** | **35/40, Python 5/10** |

Only the first row measures real requests. Other rows measure linked parsing, validation and warnings with injected completions. They exclude HTTP, model inference, quota admission and execution checks. Historical optional compiler lookup was disabled for the paired replay. The original HTTP outcomes are separately preserved.

- **Same-template subset.** The 35 unchanged cases improve from 30/35 to 35/35. Python improves from 4/5 to 5/5, Java and C++ each from 8/10 to 10/10, JavaScript stays 10/10. This avoids counting stale contracts entirely.
- **All 40 with their historical contracts.** All 34 originally accepted outputs still pass. The candidate preserves all 34 original educational warning codes and stage assignments across these responses. Compiler availability notices are counted separately. Six formatting failures recover through the bounded decoder.
- **Compatibility with today's release.** The five mismatches include four original successes and one original formatting failure. The deployed 30/40 becomes 35/40. Comparing 8/10 directly with 5/10 mixes an input change and a validator change. Even the old line-based gate scores 4/10 against the release templates.
- **Template-only control.** Keeping every current fact and approach fixed and substituting only the archived template in memory reproduces the historical-contract result for every validator and every row. Correcting the malformed single-letter Group Anagrams example and adding the Reverse Linked List follow-up did not cause these rejections.

## Chain of evidence

1. Reconciled the 12 and 28 manifest entries in local `backend/evaluation_runs/catalog_40_policy9_live/` and `backend/evaluation_runs/catalog_40_policy9_phase2/`. Each raw JSON text matches its result's captured provider content after text-mode newline handling. All 40 unique rows match the committed report by phase, problem, approach, language, HTTP outcome, token counts and rounded provider latency. The report abbreviates Two Sum II. All 34 successes also match the served four code fields after trimming.
2. In phase and manifest order, SHA-256 over concatenated UTF-8 records of slug, approach ID, language and lowercase SHA-256 hex of the raw text (fields separated by NUL, each record ending in LF) is `4e43c3b93f022ade57c1c118651092029582dd735c6cbef984f9ea58bd8ebcf6`. These are local artifacts. The original commit did not sign the raw responses or archive all outgoing messages. The correspondence is strong, with no evidence of substituted calls, but cannot prove byte identity with an independently preserved 2026 capture.
3. Reconstructed the old contexts from the read-only pre-pilot-60 backup dated November 11. The 20 earlier problems' sampled templates match the pre-expansion source in `7bb16c1c`. All 40 sampled declarations agree with the later pre-1,005 backup. Comparing the earlier backup against the clean release reproduces [16 differences across 13 problems](prelaunch_core_correctness_report.md). Only five selected **problem-language pairs** overlap. The full historical prompt reconstructed with the old provider has a consistent difference of 102 tokens between archived prompt usage and measured Harmony message content across all 40. Equal token counts alone cannot establish identical text.
4. Loaded each revision's provider and validator in a separate offline process with a fake SDK returning the stored response exactly once. Used the same slug, canonical approach ID and language, never the latest template inferred from the output. Compared results by case, including the intermediate template-only control. The 20-problem revision received the 40 prepared contexts directly.
5. The original soft-warning commit and report commit have identical linked provider and validator code. The report commit already included the [source corrections](../backend/catalog_40_pre_push_audit.md). The running database kept the legacy declarations because JSON import did not resync those seed rows. `9128258b` rebuilt a verified release and introduced structural interface checks. It changed the labels on malformed source from signature mismatch to syntax error without losing a matched success. Python compares the specified names, arguments and return annotations structurally. Equivalent-looking type spellings do not override that contract.
6. The reconstructed historical system prompt and user payloads stayed identical on fixed historical inputs through `3d3b028`. The model was `openai/gpt-oss-120b`. The linked request used temperature 0.2, a 30-second timeout and a 10,000-token cap. Today's hosted allowance is 4,096–6,000 completion tokens when admitted. All archived calls finished with `stop`, with at most 3,222 completion tokens. No truncation explains these failures. The candidate adds language-specific system instructions. User messages remain unchanged for fixed facts.

## Individual Python findings

All ten bundles start with little more than the interface. I compared the state and missing decisions in L2 and L3 with each Full Solution and ran three targeted checks per Full Solution. Starter fragments were not scored for being incomplete.

| Problem | Cause or compatibility | Continuity and tested behavior |
|---|---|---|
| Two Sum | `List[int]` → `list[int]` in argument and return | Map and complement persist. L3 leaves only the index return, a small learning step. Duplicates, negatives and a later pair pass. |
| Group Anagrams | `List[str]` and nested `List` → built-in `list` | Counting helper changes its key annotation from string to tuple. Grouping survives. Empty strings, repeated letters and multiple groups pass. |
| 3Sum | `List[int]` and nested return → built-in `list` | Sorted two-pointer scan persists. Sum variable is renamed. Full completes duplicate handling. Repeated zeros, distinct triples and no answer pass. |
| Min Stack | `push(self, val: int)` → `push(self, value: int)` | Paired minima persist despite simplifying the comparison. Duplicate minima, singleton and signed extremes pass through pushes and pops. |
| Reverse Linked List | Extra JSON encoding, then `Optional[ListNode]` → `ListNode \| None` in both positions | Four stages also supply a redundant node class. The iterative updates preserve externally supplied node identity at lengths 0, 1 and 5,000. Judge compatibility of the duplicate class is unproven. |
| Product of Array Except Self | Unchanged | Prefix to suffix progression holds. One zero, two zeros and mixed signs pass. |
| Generate Parentheses | Unchanged | Same recursive helper and branch constraints. Small outputs and the distinct count at n=8 pass. Immutable prefix strings can occupy quadratic live character space along a recursion path, beyond the explanation's linear frame count. |
| Coin Change | Unchanged | L3 has a no-op pending transition. Full changes the sentinel while preserving DP. Impossible amount, zero and a greedy counterexample pass. |
| House Robber | Extra JSON encoding only | Full completes the rolling update. Zero, a non-greedy case and a length-100 maximum-value array pass. |
| Number of Islands | Unchanged, accepted with a real algorithm failure | L3 and Full agree on DFS. Diagonal separation and maximum-size water pass. A 50×50 solid island raises `RecursionError`, well within the 300×300 limit. |

The two Python encoding failures share a cause with Java Time Based Key-Value Store and Two Sum II, plus C++ Valid Parentheses and Container With Most Water. All four source strings had literal escaped line breaks. The candidate decodes only one uniform, reversible extra layer after a parser failure, then rechecks the entire bundle. Reverse Linked List still fails the current contract. No alias conversions, parameter substitutions or production exceptions were added.

## Reliability changes and quality gate

- The Python instructions explicitly retain parameter names and annotations, leave judge types to the judge, and use an explicit stack across stages when recursion depth could exceed the interpreter limit. This targets a demonstrated risk. It cannot guarantee future answers will comply.
- The [linked regression](../backend/tests/test_linked_guidance.py) submits the same plain and extra-encoded response under both declaration versions. Only the matching version passes. A separate [offline fixture](../backend/evaluation/correctness.py) and [test](../backend/tests/test_evaluation_harness.py) reproduce the flood-fill failure. An iterative control passed all three cases.
- The additional Python checks ran only inside the existing WSL bubblewrap isolation with bounded time, memory, no network and no writable host mount. **29/30 cases passed, 9/10 answers passed every case, 15/15 cases passed among the five stale contracts.** The existing two-sum, 3Sum, Min Stack and reversal fixture sets also passed 4/4, 4/4, 2/2 and 3/3. Overlapping checks are not added to the 30. No new Java, JavaScript or C++ algorithm executions were counted. The [original study](../backend/catalog_40_policy9_live_quality_report.md) remains the source for historical execution results.
- For future offline evaluation, record the release hash, template and prompt fingerprints, validator revision, language and approach with explicit evaluation fixtures. Keep production diagnostics content-free. Compare paired outcomes and publish changed-contract cases separately. Assess retained state, helper roles, invariants and which decisions remain at each level. Allow harmless renames. Keep these teaching judgments advisory. Test final outputs separately using independent small oracles, edge cases and maximum-depth inputs only in isolation. Leave production execution disabled and label unexecuted answers `NOT_RUN`.

## Verification and next trial

- Backend discovery ran 214 tests. Linux passed 209, including disposable PostgreSQL, release reconstruction, interface coverage, mocked provider failure and cost controls. All five Windows-to-WSL tests skipped there passed from Windows. The disposable release SHA-256 stayed `e5a2190b88ec6543420b4c8adc97dae1bece31e0a1f730ae29a38be19a3d4e06` before and after.
- All 170 frontend tests passed. Development-origin and hosted beta production builds succeeded in temporary directories. No UI, cache, billing or disclosure changes were needed for this follow-up.
- Rechecked 7,000 message pairs with the cached Harmony encoding. Python peaked at 1,217 content tokens. The largest overall input remains 1,241 tokens plus unmeasured framing against a 2,000-token reservation. The independent byte check peaked at 6,164/8,000. The [diagnostics report](alpha_linked_guidance_diagnostics.md) records the updated build fingerprint. Git whitespace checks passed.

The earlier live Alpha Two Sum rejection carried `INVALID_SYNTAX`. The archived Two Sum response has a **different** failure under the release contract. The live source was never retained, so neither double encoding nor signature drift is established for that request.

After explicit owner approval, ship with the ledger paused and verify the revision, catalog and blocked AI status. For a separately approved trial, adapt and dry-run the guard first. The existing one expects an empty ledger and a hint followed by linked generation. Preserve prior attempts, check a fresh quota window, confirm zero pending and count only new attempts against a recorded baseline. Keep daily requests at two and RPM at one. Use one explicit Python Two Sum / Hash Map linked request. Only if it settles successfully, wait at least 66 seconds and confirm the existing client and global limits permit one Python Number of Islands / Depth-First Flood Fill linked request. Check all four stages in the extension including deliberate answer disclosure. Inspect the DFS depth strategy. Stop on any unexpected attempt, rejection, timeout or accounting discrepancy. No retries. Pause in all exit paths and confirm zero pending and blocked status again. No general activation is recommended from a two-request sample.
