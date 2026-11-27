# Approved 225-problem catalog import

## Approval and preserved content

On November 27, 2026 (Pacific), the project owner explicitly accepted the completed Codex editorial review and approved the 65 staged 160-to-225 records. The approved JSON copies in `catalog/problems/` preserve every staged record's `slug`, `spec`, `approaches`, and `related` content exactly. Only provenance changed: `reviewed` is `true`, the reviewer records the delegated Codex review and project-owner approval, and the permission note records that approval without claiming a LeetCode redistribution license.

The original 65 files in `catalog/staged_225/` remain `reviewed: false`, the reviewed factual inputs remain in `catalog/facts_225/`, and the ignored raw drafts and checkpoints remain unchanged. No editorial content was regenerated. The original First Bad Version checkpoint remains stale relative to its corrected staged C++ submission shell and was intentionally not regenerated; the approved record matches the reviewed facts.

## Local database import

- FastAPI SQLite file: `backend/leetcoach.db`.
- Online SQLite backup taken before import: `backend/backups/leetcoach-before-225-20261127T081559Z.db`.
- Backup SHA-256: `09b01eea639d7b9b280fb7ad9ed4f5f7e617d91d6fa8eabc0f5057e629df9be2`.
- The backup contained 162 Problem rows and 648 language templates. It passed `PRAGMA integrity_check` and `PRAGMA foreign_key_check`.
- The importer validated all 185 reviewed JSON records. The first plan and apply each reported **65 creates, 0 updates, 120 unchanged records, and 0 child deletions**.
- Every Problem and child column, including internal database IDs, for all 162 preimport rows matched the backup after import. No original record changed or disappeared. The added rows are exactly the 65 approved slugs.
- A repeat plan and apply reported **0 creates, 0 updates, 185 unchanged records, and 0 child deletions**. A complete snapshot of all 227 physical Problem rows and their children was unchanged by the repeat import.

Final local counts:

- **225** real catalog problems.
- **2** preserved synthetic problems (`synthetic-array-check` and `synthetic-tree-check`).
- **227** total physical Problem rows.
- **341** canonical approaches belonging to real problems.
- **900** language templates belonging to real problems (225 problems × 4 languages).
- **908** total physical language templates, including the synthetic rows.

The final database returned `ok` from `PRAGMA integrity_check` and no rows from `PRAGMA foreign_key_check`.

## API and regression verification

The in-process FastAPI test client, connected to the actual imported SQLite database, returned HTTP 200 for both problem-analysis and related-problem routes for all 65 new slugs, and every analysis response contained at least one canonical approach. No generation route called a live provider.

The catalog boundary regressions passed for the 50-, 110-, 160-, and 225-problem milestones. The 225-problem regression validates exact fact parity, approved-copy parity, four-language problem context, fresh disposable import counts, preservation of the original 160, repeat import, foreign keys, API serialization, and representative mocked Policy 9 guidance.

- Backend: **157/157 tests passed** in 162.626 seconds.
- Frontend: **104/104 tests passed**.
- Frontend production build: passed (`tsc && vite build`).
- Catalog JSON submission shells: the pilot verified all **260/260** with the available local syntax/compile checks (65 each for Python, JavaScript, Java, and C++ with platform type stubs).
- No real Groq request was made. Backend evaluation tests used mocked providers and temporary directories.

## Known limits

Submission-shell checks establish syntax and entry-point compatibility; they do not execute generated solutions. Live Groq Policy 9 Starter Code and Full Solution generation, and live Full Solution correctness across the 65 new problems, remain **NOT_RUN**. Representative Policy 9 coverage uses mocked providers and does not establish live answer quality. Related-problem cards remain editorial recommendations and may intentionally point outside the supported catalog.

The SQLite database, backup, credentials, raw Editorial Generator drafts, checkpoints, and temporary test output are local-only and excluded from the commit. The historical selection, generation usage, per-problem review, corrections, and preserved First Bad Version checkpoint limitation remain documented in `catalog_225_pilot_report.md`.
