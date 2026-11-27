# Approved 160-problem catalog import

## Approval and preserved content

On November 26, 2026 (Pacific), the project owner explicitly accepted the completed Codex editorial review and approved the 50 staged 110-to-160 records. The approved JSON copies in `catalog/problems/` preserve every staged record's `slug`, `spec`, `approaches`, and `related` content exactly. Only provenance changed: `reviewed` is `true`, the reviewer records the delegated Codex review and project-owner approval, and the permission note records that approval without claiming a LeetCode redistribution license.

The original 50 files in `catalog/staged_160/` remain `reviewed: false`, the reviewed factual inputs remain in `catalog/facts_160/`, and the ignored raw drafts and checkpoints remain unchanged. No editorial content was regenerated. In particular, the four raw checkpoints whose original fingerprints became stale after factual corrections were intentionally not regenerated; the approved records match the corrected facts.

## Local database import

- FastAPI SQLite file: `backend/leetcoach.db`.
- Online SQLite backup taken before import: `backend/backups/leetcoach-before-160-20261127T013120Z.db`.
- Backup SHA-256: `ea6df2a067debe9ded67ed8ebc7156cd29914e0b3e4e07bc0c89858ffdcca93c`.
- The backup contained 112 Problem rows and passed `PRAGMA integrity_check` and `PRAGMA foreign_key_check`.
- The importer validated all 120 reviewed JSON records. The first plan and apply each reported **50 creates, 0 updates, 70 unchanged records, and 0 child deletions**.
- Every Problem and child column, including internal database IDs, for all 112 preimport rows matched the backup after import. No original record changed or disappeared. The added rows are exactly the 50 approved slugs.
- A repeat plan and apply reported **0 creates, 0 updates, 120 unchanged records, and 0 child deletions**. A complete snapshot of all 162 physical Problem rows and their children was unchanged by the repeat import.

Final local counts:

- **160** real catalog problems.
- **2** preserved synthetic problems (`synthetic-array-check` and `synthetic-tree-check`).
- **162** total physical Problem rows.
- **244** canonical approaches belonging to real problems.
- **640** language templates belonging to real problems (160 problems × 4 languages).
- **648** total physical language templates, including the synthetic rows.

The final database returned `ok` from `PRAGMA integrity_check` and no rows from `PRAGMA foreign_key_check`.

## API and regression verification

The in-process FastAPI test client, connected to the actual imported SQLite database, returned HTTP 200 for both problem-analysis and related-problem routes for all 50 new slugs, and every analysis response contained at least one canonical approach. No generation route called a live provider.

The catalog boundary regressions passed for the 50-, 110-, and 160-problem milestones. The 160-problem regression validates exact fact parity, reviewed-copy parity, four-language problem context, fresh disposable import counts, preservation of the original 110, repeat import, foreign keys, API serialization, and representative mocked Policy 9 guidance.

- Backend: **156/156 tests passed** in 135.825 seconds.
- Frontend: **104/104 tests passed** on the clean full-suite rerun. An earlier concurrent run had one timing-sensitive hint-disclosure failure; the isolated file then passed 18/18 and the complete rerun passed 104/104 without a code change.
- Frontend production build: passed (`tsc && vite build`).
- Catalog JSON submission shells: the pilot verified all **200/200** with the available local syntax/compile checks (50 each for Python, JavaScript, Java, and C++ with platform type stubs).
- No real Groq request was made. Backend evaluation tests used mocked providers and temporary directories.

## Known limits

Submission-shell checks establish syntax and entry-point compatibility; they do not execute generated solutions. Live Groq Policy 9 Starter Code and Full Solution generation, and live Full Solution correctness across the 50 new problems, remain **NOT_RUN**. Representative Policy 9 coverage uses mocked providers and does not establish live answer quality. Related-problem cards remain editorial recommendations and may intentionally point outside the supported catalog.

The SQLite database, backup, credentials, raw Editorial Generator drafts, checkpoints, and temporary test output are local-only and excluded from the commit. The historical selection, generation usage, per-problem review, corrections, and preserved fingerprint limitation remain documented in `catalog_160_pilot_report.md`.
