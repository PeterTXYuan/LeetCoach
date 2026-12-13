# LeetCoach 745→810 catalog finalization

Date: 2026-12-13 (America/Los_Angeles)

## Editorial outcome

The 65 `gpt-6-luna`/High drafts were reviewed independently and promoted without regeneration. The source facts and original drafts remain available; the staged records remain `provenance.reviewed: false`. Approved copies in `catalog/problems/` have `reviewed: true` and omit the staged permission note's now-inaccurate “editorial is unreviewed” sentence. Editorial fields match the staged copies exactly.

The [per-problem review ledger](catalog_810_review_ledger.md) covers all **65 records and 69 approaches**. First-pass approval was **52/65 (80.0%)**: Easy **12/12**, Medium **25/32**, Hard **15/21**. Ten records needed substantive algorithm, feasibility, or factual corrections; three needed only weak related-card removals. Notable corrections include tracking the greatest uncommon-subsequence length rather than the first valid length, handling singleton parity for Maximum Top, using iterative DFS for a possible 100,000-node tree, and explicitly awarding a point to Alice when her move wins. All 21 Hard problems received a separate constraint and invariant review; six needed correction (four substantive, two related-card-only). This is editorial approval, not proof of a future generated implementation.

Phase 1's deterministic related-card amendment did not alter Luna editorial content in any of the 65 original assembled drafts; one title had whitespace normalization. The corrected Count Winning Sequences fact file now differs from its historical generator fingerprint. Its original raw draft and checkpoint are preserved as historical evidence and were not regenerated.

The 57 retained related cards have no duplicate links or supported-catalog title/difficulty mismatches. Eleven intentionally target problems outside LeetCoach's current catalog. Their slugs, titles, and difficulties were checked against accessible official problem pages; the Practice action opens an official LeetCode URL and makes no Coach-coverage claim. Four weak recommendations were removed rather than replaced with filler.

## Submission interfaces and limits

The 65 four-language contracts have consistent function names and parameter counts across Python, Java, JavaScript, and C++. Return shapes and high-risk `TreeNode`, `ListNode`, `CustomFunction`, nested-array, and 64-bit integer requirements were reviewed against the facts and existing catalog conventions. All **260 shells** passed available local checks: 65 Python parses, 65 JavaScript syntax checks, 65 Java compilations, and 65 C++17 compilations. This checks syntax and plausible interfaces, not implementation correctness. **Exact current official editor stubs were not independently accessible for all 260 shells**, so byte-for-byte official equivalence is unverified for every new problem. No confirmed or suspected substantive signature mismatch remains after best-effort review.

No real Groq request or Policy 9 Full Solution execution was performed. Full Solution correctness for these new records remains untested.

## Database protection and import

The configured FastAPI database is `backend/leetcoach.db`. Before import, an online SQLite backup and a complete row-and-ID snapshot of all nine application tables were made and integrity-checked:

- Backup: `backend/catalog/drafts/pilot_810/leetcoach_pre_810_20261213T091851Z.db`
- Snapshot: `backend/catalog/drafts/pilot_810/pre_import_snapshot_20261213T091851Z.json`

These are local and Git-ignored. The baseline held 747 physical problem rows and 2,988 language templates. Every pre-existing row in every table remained identical after import, including both synthetic problem rows and their children.

| Importer step | Create | Update | Unchanged | Child deletions |
| --- | ---: | ---: | ---: | ---: |
| Validate | 770 approved JSON valid | — | — | — |
| Plan | 65 | 0 | 705 | 0 |
| Apply | 65 | 0 | 705 | 0 |
| Repeat plan and apply | 0 | 0 | 770 | 0 |

Final state: **810 real + 2 synthetic = 812 physical problems**, **3,240 real + 8 synthetic = 3,248 physical templates**, and **1,195 real + 2 synthetic = 1,197 physical approaches**. Exactly one primary approach resolves for every physical problem. `PRAGMA integrity_check` returned `ok`; `PRAGMA foreign_key_check` returned no violations.

## Verification

| Check | Result |
| --- | --- |
| Staged structural validation and factual parity | 65/65 pass |
| Approved importer validation | 770/770 pass |
| Original 745-row and child-record snapshot | Preserved exactly |
| Importer idempotency | 770 unchanged, zero writes |
| Four-language submission shells | 260/260 parse/compile pass |
| Cross-language entry-point and arity audit | 65/65 consistent |
| Focused invariant checks | Alternating-run counts exhaustively matched direct circular scans for binary arrays of length 4–8; stair combinatorics matched bounded brute force for targets 0–19; Maximum Top candidate logic matched exact-move state search for lengths 1–4 and moves 0–6 |
| All 65 new analysis and related routes | PASS in focused pilot regression |
| All 260 new language contexts | PASS in focused pilot regression |
| Mocked Policy 9 integration | PASS in focused pilot regression; no provider call |
| Historical and 810 pilot regressions | 14/14 PASS within complete suite |
| Complete backend suite | 166/166 PASS (338.139 s) |
| Frontend Vitest | 104/104 PASS |
| Frontend production build | PASS |
| `git diff --check` | PASS before commit |

## Hybrid model assessment

| Recorded generation measure | 810 Luna/High | 745 Luna/High | 680 Sol/Medium |
| --- | ---: | ---: | ---: |
| Calls / first-attempt successes | 65 / 65 | 65 / 65 | 65 / 65 |
| Input tokens | 915,063 | 913,811 | 1,111,280 |
| Cached input, included above | 559,744 | 470,656 | 894,720 |
| Output tokens | 46,657 | 35,442 | 31,633 |
| Reasoning output, included above | 24,698 | 15,810 | 4,507 |
| Independent first-pass approval | 52/65 | 54/65 | Not recorded |

The 810 draw contains 21 Hard problems, while the 745 draw had none, so these are not controlled quality or token-efficiency comparisons. Luna High remains a reasonable **offline draft** model only with the independent review gate: 10 substantive corrections in this mixed batch make unattended promotion unsuitable. The 680 Sol batch lacks a comparable first-pass review measure. Review-session token usage is unavailable; the table records generator usage, not actual billing or savings.

## Git delivery

Catalog commit **`5b8cc59580780b10c0333c6184b29a624e4b7d76`** was pushed to `origin/master`. This report is delivered as a separate follow-up commit so the catalog SHA and completed verification can be recorded. No database, backup, credentials, raw drafts, checkpoints, temporary scripts, or build output belongs in either commit.
