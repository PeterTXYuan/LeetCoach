# LeetCoach 225 to 290 catalog finalization

Date: 2026-11-27

## Outcome

The 65 reviewed problems were approved, copied into `backend/catalog/problems/`, imported into the actual FastAPI SQLite database, committed, and pushed to `origin/master`.

- Catalog commit: `f186cb8` (`Expand reviewed catalog to 290 problems`)
- Push status: successful, `master -> origin/master`
- Import result: 65 creates, 0 updates, 0 deletions
- Repeat import result: 250 unchanged approved JSON records
- Live Groq calls: 0

## Approval and source preservation

All 65 staged records were revalidated against `backend/catalog/facts_290/` and `backend/catalog_290_pilot_report.md` before approval:

- 65 fact files
- 65 staged files
- 65 report-listed slugs
- no duplicate or pre-existing approved destination slugs
- no factual-field mismatches
- all staged records remained `provenance.reviewed: false`

Approved copies preserve `slug`, `spec`, `approaches`, and `related` exactly and change only `provenance.reviewed` to `true`. The original staged files remain unapproved. Raw drafts, checkpoints, and fingerprints were not modified or regenerated.

## Database backup

- Active database: `C:\Users\yuant\My_Projects\LeetCoach\backend\leetcoach.db`
- Backup: `C:\Users\yuant\My_Projects\LeetCoach\backend\backups\leetcoach-pre-290-20261127-153955.db`
- Pre-import SHA-256: `5820D2587AC3F2262603F17693D0F910203CDC6F3FD1215DFCCF58CE689B1418`
- Post-import SHA-256: `BC80FE4F867BE38CFFA83B32B628C56423B7CF58A9F729C9B050F1B9C41284C9`
- Backup hash matched the active database before import.

The database and backup are ignored by Git and were not committed.

## Importer workflow

The existing importer was used without architectural changes:

1. `validate` accepted all 250 reviewed JSON catalog files.
2. `plan` returned 65 creates, 185 unchanged records, 0 updates, and an empty `deleteChildren` map.
3. `apply` returned the same plan and completed atomically.
4. A second plan and apply returned 250 unchanged records, 0 creates, 0 updates, and no child deletions.

## Final database integrity

- Physical problem rows: 292
- Real catalog problems: 290
- Preserved synthetic rows: `synthetic-array-check`, `synthetic-tree-check`
- Physical submission-template rows: 1,168
- Real-problem language templates: 1,160
- New problem API routes checked: 65 problem routes and 65 related routes
- New problem/language contexts checked: 260
- Foreign-key violations: 0
- Existing keyed rows compared against backup: 4,299, all unchanged

The comparison covered every pre-import row in each keyed database table, preserving original problem IDs, approach IDs, specifications, templates, recognition signals, related cards, and synthetic records.

## Tests

- Catalog pilot tests: 6 passed
- Complete backend suite: 158 passed in 166.527 seconds
- Frontend suite: 104 passed across 6 files
- Frontend production build: passed with TypeScript and Vite
- Cached diff whitespace check: passed
- Mocked Policy 9 catalog integration: passed

No test used a real Groq request. Evaluation-harness tests that display live-call progress use fake clients.

## Committed files

The catalog commit contains:

- 65 reviewed factual inputs in `backend/catalog/facts_290/`
- 65 preserved unapproved records in `backend/catalog/staged_290/`
- 65 approved records in `backend/catalog/problems/`
- `backend/catalog_290_pilot_report.md`
- `backend/tests/test_catalog_pilot_290.py`
- historical catalog-count test updates for the approved 290-problem state

It does not contain SQLite files, backups, credentials, raw generator drafts, or checkpoints.

## Preserved limitations

- Policy 9 Full Solution correctness has not been live-tested across the 65 new problems. Catalog validation and mocked provider integration do not prove generated solution correctness.
- The six raw draft fingerprints for `candy`, `design-twitter`, `flatten-nested-list-iterator`, `guess-number-higher-or-lower`, `populating-next-right-pointers-in-each-node-ii`, and `rectangle-area` remain stale after reviewed factual or submission-contract corrections. Their corrected staged and approved records match the reviewed facts. The raw checkpoints remain preserved for audit history.
- Submission shells were syntax or compile checked, but LeetCode's hidden execution harness was unavailable.

No remaining catalog-import blocker was found.
