# LeetCoach 810→875 catalog finalization

Date: 2026-12-13 (America/Los_Angeles)

## Editorial review and approval

The 65 checkpointed `gpt-6-luna`/High drafts were reviewed independently in this Sol session. The [review ledger](catalog_875_review_ledger.md) records a decision for every problem and all 69 original approaches. One invalid alternative was removed, leaving 68 approved approaches. **48/65 (73.8%)** passed on the first review; 13 needed substantive algorithm, complexity, factual, or implementation-feasibility corrections, and four needed only minor teaching or related-card corrections. The 22 Hard problems had 12/22 first-pass approval and nine substantive corrections. Staged copies remain `provenance.reviewed: false`; promoted copies are reviewed. Original Luna drafts, payloads, checkpoints, and usage records remain untouched in the ignored pilot directory.

Notable fixes cover a two-seat occupancy mask for Maximum AND Sum, exact fraction comparison for Equal Rational Numbers, legal cat moves and terminal states for Cat and Mouse, integer time units for Minimum Skips, and iterative traversals for two 100,000-node tree cases. Focused reference-versus-brute checks passed for Maximum AND Sum (180 cases), consecutive-element DP (120), K-Sum (150), Minimum Skips (150), and Balanced Permutations (60). These checks support the editorial algorithms; they do not test future generated Full Solutions.

Of 53 preliminary related cards, two weak recommendations were removed. The 51 retained links passed duplicate and supported-target metadata checks; seven intentionally open official pages outside the LeetCoach catalog. The Practice card makes no promise of Coach support for external targets.

## Submission contracts and source limits

All 65 factual inputs were checked against their staged records and verified source provenance. Cross-language function or class names, parameter counts, return shapes, judge-provided APIs, and wide integer needs were reviewed. **65 Python AST parses, 65 JavaScript syntax checks, 65 Java compilations, and 65 C++17 WSL compilations passed.** These are submission shells, not complete solutions. Exact current official interactive editor snippets were unavailable for independent confirmation of every shell; byte-for-byte parity is **unverified**, and no confirmed or suspected substantive signature mismatch remains after best-effort review. Live Groq generation and Full Solution runtime correctness were **not tested**.

## Hybrid model evidence

| Recorded measure | 875 Luna/High | 810 Luna/High | 745 Luna/High | 680 Sol/Medium |
| --- | ---: | ---: | ---: | ---: |
| Completed calls | 65 | 65 | 65 | 65 |
| First-attempt successes | 65 | 65 | 65 | 65 |
| Input tokens | 915,242 | 915,063 | 913,811 | 1,111,280 |
| Cached input, included above | 445,056 | 559,744 | 470,656 | 894,720 |
| Output tokens | 53,527 | 46,657 | 35,442 | 31,633 |
| Reasoning output, included above | 30,107 | 24,698 | 15,810 | 4,507 |
| First-pass editorial approvals | 48 | 52 | 54 | Not recorded |

The 875 draw has 15 Easy, 28 Medium, and 22 Hard problems; the earlier draws differ, so these are not controlled model-quality or cost comparisons. Per-difficulty recorded usage and approval rates are in the pilot report and review ledger. The original serial generation was stopped after nine checkpoints; one canceled in-flight call may have unknown usage and is excluded from the recorded totals. Review-session token usage is unavailable. Tokens are recorded usage, not a billing estimate. Luna/High remains suitable for offline drafts **only with mandatory independent review**, particularly for Hard problems: nine of 22 needed substantive fixes.

## Protected database import

The FastAPI database is `backend/leetcoach.db`. Before import, an online backup was integrity-checked at `backend/catalog/drafts/pilot_875/leetcoach_pre_875_20261214T033239Z.db`, and a complete nine-table row-and-ID snapshot was saved at `backend/catalog/drafts/pilot_875/pre_import_snapshot_20261214T033239Z.json`. Both are local and Git-ignored. The backup has 812 physical problems and 3,248 physical templates. Every pre-existing row, stable ID, and owned child row matched the snapshot after import.

| Importer step | Creates | Updates | Unchanged approved JSON | Child deletions |
| --- | ---: | ---: | ---: | ---: |
| Validate | 835 valid | — | — | — |
| Plan | 65 | 0 | 770 | 0 |
| Apply | 65 | 0 | 770 | 0 |
| Repeat plan and apply | 0 | 0 | 835 | 0 |

Final local state: **875 real + two synthetic = 877 physical problems**, **3,500 real + eight synthetic = 3,508 physical templates**, and **1,263 real + two synthetic = 1,265 physical approaches**. There are 835 approved JSON records plus 40 legacy seed problems. SQLite `integrity_check` returned `ok`; `foreign_key_check` returned no violations; exactly one primary approach resolves for every physical problem.

## Verification

| Check | Result |
| --- | --- |
| Staged structural validation and factual parity | 65/65 PASS |
| Approved importer validation | 835/835 PASS |
| Full nine-table pre-import snapshot | Preserved exactly |
| Importer repeat apply | 835 unchanged; zero writes |
| Four-language submission shells | 260/260 parse/compile PASS |
| All 65 new analysis and related routes | PASS in focused pilot regression |
| All 260 new language contexts | PASS in focused pilot regression |
| Mocked Policy 9 integration | PASS in focused pilot regression; no provider call |
| Historical and current catalog pilot regressions | 15/15 PASS |
| Complete backend suite | 167/167 PASS (309.167 s); evaluation-harness “live” labels used patched fake clients, with no network provider call |
| Frontend Vitest | 104/104 PASS |
| Frontend production build | PASS |
| `git diff --check` and staged diff check | PASS |

## Git delivery

Catalog commit **`8d62c736bd76de0165920b9ed6df618bf0b1f24c`** was pushed to `origin/master`. This report is delivered as a separate follow-up commit to record that SHA and final verification. Neither commit includes the SQLite database, backup, credentials, raw drafts, checkpoints, temporary scripts, or build output.
