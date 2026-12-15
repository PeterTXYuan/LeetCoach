# LeetCoach 875→940 catalog finalization

Date: 2026-12-14 (America/Los_Angeles)

## Independent review

All 65 Luna/High drafts and 68 proposed approaches were independently reviewed. The [per-problem ledger](catalog_940_review_ledger.md) records **45/65 first-pass approvals**, **14 substantive** and **six minor** staged corrections. One invalid alternative was removed, leaving 67 approved new approaches. The three verified fact amendments are reflected in `facts_940` and staged records; pre-amendment facts and untouched Luna drafts/checkpoints remain in the ignored pilot directory. The changed facts intentionally make those three historical fingerprints stale. No editorial regeneration occurred.

Focused independent reference checks compared Maximum Removals DP with exhaustive subsets (300 cases), Ideal Arrays counting with enumeration (28), and combined eligibility counting (864). The 41 retained related cards have unique, supported targets with checked titles and difficulties; seven weak cards were removed. Originality was checked heuristically, not proven by a similarity score.

## Sources, signatures, and limitations

The 65 factual records have source provenance; best-effort review checked four-language function/class names, parameter and return shapes, supplied data structures, and catalog conventions. All 260 submission shells passed local checks: 65 Python AST, 65 JavaScript syntax, 65 Java compilation, and 65 C++17 WSL compilation. Exact current LeetCode interactive-editor parity is **not independently confirmed** for every shell; no confirmed or suspected substantive signature discrepancy remained after review. Syntax-valid shells do not prove future generated solutions correct. No real Groq generation or live Full Solution correctness test was run.

## Protected database import

The FastAPI database is `backend/leetcoach.db`. Before import, an integrity-checked online backup was saved at `backend/catalog/drafts/pilot_940/leetcoach_pre_940_20261215T011252Z.db`; the nine-table, row-and-ID baseline is `backend/catalog/drafts/pilot_940/pre_import_snapshot_20261215T011252Z.json`. Both are local and Git-ignored. Every one of the 877 pre-existing physical Problem rows and all owned child rows matched the snapshot after import.

| Importer step | Creates | Updates | Unchanged approved JSON | Child deletions |
| --- | ---: | ---: | ---: | ---: |
| Validate | 900 valid | — | — | — |
| Plan and apply | 65 | 0 | 835 | 0 |
| Repeat plan and apply | 0 | 0 | 900 | 0 |

Final local state: **940 real plus two synthetic = 942 physical problems**, **3,760 real plus eight synthetic = 3,768 physical language templates**, and **1,330 real plus two synthetic = 1,332 physical approaches**. There are 900 approved JSON records plus 40 legacy seed problems. SQLite integrity returned `ok`; foreign-key check found no violations; exactly one primary approach resolves for each physical problem.

## Verification

| Check | Result |
| --- | --- |
| Stage structural validation and factual parity | 65/65 PASS |
| Approved copies retain staged content; reviewed provenance and permission note updated | 65/65 PASS |
| Approved importer validation | 900/900 PASS |
| Full nine-table baseline snapshot | Preserved exactly |
| Repeat importer apply | 900 unchanged; zero writes |
| Four-language submission shells | 260/260 PASS |
| All 65 new analysis and related routes | PASS in focused pilot regression |
| All 260 new language contexts | PASS in focused pilot regression |
| Mocked Policy 9 integration | PASS in focused pilot regression; no provider call |
| Historical/current catalog pilot regressions | 16/16 PASS (159.50 s) |
| Complete backend suite | 168/168 PASS; 2,604 subtests; one dependency deprecation warning (494.49 s) |
| Frontend Vitest | 104/104 PASS |
| Frontend production build | PASS |
| `git diff --check` | PASS |

## Generator evidence and future scale

The [Phase 1 pilot report](catalog_940_pilot_report.md) records 65 first-attempt successful Luna/High calls: **913,167 input tokens** including **486,912 cached**, **43,833 output tokens** including **21,925 reasoning output**. Review-session token usage is unavailable. Across the three Luna/High batches with Hard-problem counts recorded (810, 875, 940), Hard first-pass approval was 37/59. The draws differ, so this is operational evidence rather than a controlled model comparison. Independent review remains necessary; the 940 batch needed six substantive Hard corrections.

## Git delivery

Catalog commit `38d3d17` was pushed to `origin/master`. This finalization report is delivered as a separate follow-up commit. Neither commit includes the SQLite database, backup, credentials, raw drafts, checkpoints, temporary scripts, or build output.
