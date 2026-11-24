# Approved 110-problem catalog import

## Approval and content

On November 23, 2026 (Pacific), the project owner explicitly approved the 50 staged 60-to-110 records and delegated final editorial acceptance to the completed review. The 50 approved JSON copies in `catalog/problems/` preserve each staged record's `slug`, `spec`, `approaches`, and `related` content exactly. Only provenance changed: `reviewed` is `true`, and the permission note records the approval and known limits. The original `catalog/staged_110/` files remain `reviewed: false`; the 50 manually reviewed factual inputs remain in `catalog/facts_110/`. No editorial regeneration occurred. These are original restatements based on manual source review; no LeetCode redistribution license is claimed.

## Local database import

- Live SQLite file: `backend/leetcoach.db` (configured FastAPI database).
- Online SQLite backup taken before import: `backend/backups/leetcoach-before-110-20261124T044833Z.db`; backup integrity check passed and contained the original 62 rows. Backup SHA-256: `9382ea87b48c6dfd487927ee23f8396b13aad2a752ce2a26ddad72a15ed8ac62`.
- Existing Catalog Importer `validate`: 70 reviewed JSON files valid.
- Existing Catalog Importer `plan`: 50 creates, 0 updates, 20 unchanged, 0 child deletions.
- Existing Catalog Importer `apply`: completed. The subsequent plan and repeat apply both reported 0 creates, 0 updates, 70 unchanged, 0 child deletions; a full row-and-child snapshot of all 112 rows stayed identical on repeat.
- Compared every preimport Problem and child column, including internal IDs, against the online backup. All original 62 rows are unchanged. The added rows are exactly the 50 approved slugs.
- Final local counts: **110 real catalog problems**, **2 existing synthetic problems**, **112 total physical Problem rows**, **162 real canonical approaches**, and **440 language templates belonging to real problems**. `PRAGMA foreign_key_check` returned no violations; `PRAGMA integrity_check` returned `ok`.

## Verification and limitations

The in-process FastAPI test client, connected to the actual local SQLite file, returned HTTP 200 for analysis and related-problem routes for every one of the 50 new slugs. The disposable catalog regression test checks a fresh 40-problem seed, original 20 reviewed imports, all 50 new imports, four-language context for each new problem, repeat import, original 60 snapshot, and representative mocked Policy 9 guidance. The full backend suite passed: **155 tests in 141.682 seconds**. Its evaluation tests use fake clients and test-only credentials; no real Groq request was made. `git diff --cached --check` passed.

The new C++ submission contracts were reviewed but were **not** compilation-tested end to end. Live Groq Policy 9 Starter Code and Full Solution generation and solution correctness across the 50 new problems remain **untested**. The representative Policy 9 route uses a mocked provider and does not establish live answer quality. Direct requests to `localhost:8000` timed out and no port 8000 listener was detected during this import; in-process API checks passed, but the backend must be started or restarted for extension preview.

The ignored SQLite file, backup, environment credentials, and raw generator checkpoints are local only and are excluded from the commit. The historical preapproval source and quality review remains in `catalog_110_pilot_report.md`.
