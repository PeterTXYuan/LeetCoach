# LeetCoach 680→745 catalog finalization

Date: 2026-12-12 (America/Los_Angeles)

## Outcome

**FINALIZATION COMPLETE — 745 PROBLEMS.** The 65 independently reviewed Luna drafts
were promoted and imported without regenerating editorial content. The existing
680-problem catalog and two synthetic local rows were preserved. The 65 original
staged copies remain `provenance.reviewed: false`; approved copies are in
`catalog/problems/` with `reviewed: true`. The approved copies also use the
fact-file permission note, removing the generated draft's now-inaccurate
"editorial is unreviewed" sentence. Their specs, approaches, and related cards
match the staged copies exactly.

## Review and submission interfaces

The 65-problem, 72-approach independent Sol review is documented per problem in
`catalog_745_review_ledger.md`: **54/65 (83.1%)** passed editorial review on the
first pass; **2** records needed substantive factual or explanation corrections and
**9** needed minor-only editorial changes. The original Luna drafts and checkpoints
were preserved. No Luna generation was repeated.

The revised signature gate used a best-effort comparison of all 260 submission
shells against the reviewed problem facts and existing catalog conventions. The
cross-language audit found no class, entry-point name, or parameter-count mismatch.
Return types, parameter types, array/list shapes, and the all-`Solution` interfaces
were manually checked for consistency with the tasks. The higher-risk contracts were
cross-checked against available published references, including the
[official LeetCode Smallest Subarrays editorial](https://leetcode.com/problems/smallest-subarrays-with-maximum-bitwise-or/editorial/)
for its C++ signature, [LeetCode's editor guidance](https://support.leetcode.com/hc/en-us/articles/360012016874-Start-your-Coding-Practice),
and published examples for [problem 3106](https://leetcode.doocs.org/en/lc/3106/),
[problem 1915](https://algo.monster/liteproblems/1915), and
[problem 2610](https://leetcode.ca/2023-01-22-2610-Convert-an-Array-Into-a-2D-Array-With-Conditions/).
No confirmed or suspected substantive signature discrepancy remained.

**Exact current LeetCode editor stubs were not directly available for the full
260-shell matrix.** The per-problem ledger identifies all 65 affected records;
each has at least one language whose exact official editor snippet was not
independently confirmed. Local syntax/compilation and published solution examples
support interface plausibility but do not establish byte-for-byte official parity.
This was accepted under the owner's revised best-effort gate, not represented as
exact official verification. The Add Binary difficulty discrepancy was addressed
only in the new Add Strings related card; the older catalog entry was not changed.

## Database protection and import

FastAPI's configured SQLite file was `backend/leetcoach.db`. Before any database
write, an online backup and complete row snapshot were made and integrity-checked:

- Backup: `backend/catalog/drafts/pilot_745/leetcoach_pre_745_20261212T082525Z.db`
- Snapshot: `backend/catalog/drafts/pilot_745/pre_import_snapshot_20261212T082525Z.json`

Both are local and Git-ignored. The snapshot contained all 682 original physical
problem rows, 2,728 templates, and every other table row and stable ID. All of
those rows were compared with the post-import database and remained equal in every
stored SQLite value and row ID.

| Importer stage | Create | Update | Unchanged | Child deletions |
| --- | ---: | ---: | ---: | ---: |
| Validate | 705 reviewed JSON files valid | — | — | — |
| Initial plan | 65 | 0 | 640 | 0 |
| Initial apply | 65 | 0 | 640 | 0 |
| Repeat plan | 0 | 0 | 705 | 0 |
| Repeat apply | 0 | 0 | 705 | 0 |

Final database: **745 real + 2 synthetic = 747 physical problems**; **2,980
real + 8 synthetic = 2,988 physical language templates**; 1,126 real canonical
approaches (1,128 physical). All 745 real problems resolve exactly one primary
approach. `PRAGMA integrity_check` returned `ok`, and `PRAGMA foreign_key_check`
returned no violations. All 65 new problem-analysis routes and 65 related routes
returned HTTP 200; all 260 new four-language contexts resolved. Mocked Policy 9
integration passed without a provider network call.

## Regression verification

| Check | Result |
| --- | --- |
| Python submission-shell parsing | 65/65 PASS |
| JavaScript `node --check` | 65/65 PASS |
| Java `javac` | 65/65 PASS |
| C++17 WSL `/usr/bin/g++ -std=c++17 -fsyntax-only` | 65/65 PASS |
| Cross-language entry-point/class/arity audit | 65 problems, 260 shells; 0 discrepancies |
| Historical and current catalog pilot regressions | 13/13 PASS (69.930 s) |
| Complete backend suite | 165/165 PASS (282.795 s) |
| Frontend Vitest suite | 104/104 PASS |
| Frontend production build | PASS |
| `git diff --cached --check` before catalog commit | PASS |
| Forbidden staged-path scan | PASS; no DBs, backups, credentials, drafts, checkpoints, or build output |

Historical tests were changed only to expect 705 reviewed JSON records and exclude
`staged_745` when reconstructing earlier milestones. The focused 745 test checks
approved-copy parity, the 680 baseline, exact create counts, idempotency, all new
routes/contexts, and mocked Policy 9 integration. The backend evaluation tests use
fake providers even when their synthetic counters call a test case "live"; no real
Groq request was made for this finalization.

## Hybrid generation assessment

| Recorded generation metric | 745 Luna/High | Previous 680 Sol/Medium |
| --- | ---: | ---: |
| Calls / first-attempt successes | 65 / 65 | 65 / 65 |
| Input tokens | 913,811 | 1,111,280 |
| Cached input tokens (included above) | 470,656 | 894,720 |
| Output tokens | 35,442 | 31,633 |
| Reasoning output tokens (included above) | 15,810 | 4,507 |
| Comparable independent first-pass approval | 54/65 for this batch | Not recorded |

Luna had zero retries, timeouts, or unknown-usage attempts. The Sol review session's
separate token consumption is unavailable, and there is no reliable billing record
for this ChatGPT-authenticated CLI workflow; no generation or combined cost saving
is claimed. The new batch is **56 Easy, 9 Medium, 0 Hard**, so its ease-biased
selection limits any direct quality or cost comparison. Luna remains an
experimental generator choice pending a comparable mixed-difficulty batch.

## Known limits and Git delivery

Submission shells were parsed or compiled, but no complete Policy 9 Full Solution
was generated or executed for the 65 problems. Future generated answers may be
wrong despite valid catalog metadata and must be judged separately. Official
problem pages and editor contracts may change after the fixed fact-review date.

Catalog commit **`498740311aab70607d92fc940aca27db1f5882b4`** was pushed to
`origin/master`. This finalization report is delivered as a separate follow-up
commit so the catalog SHA and completed verification can be recorded here. No
SQLite database, backup, credentials, raw drafts, checkpoints, temporary scripts,
or generated build output was committed.
