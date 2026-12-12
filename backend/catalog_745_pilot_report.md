# LeetCoach 680→745: Phase 1 Luna generation

Date: 2026-12-11 (America/Los_Angeles)

## Status

**READY FOR INDEPENDENT SOL REVIEW.** The 65 new factual inputs and 65 unapproved editorial drafts exist. All 65 passed the existing importer structural validator and the separate factual-parity and checkpoint check. This status covers Phase 1 only; editorial correctness, teaching quality, and production import have not been approved.

## Selection and factual sources

- Baseline: 640 approved JSON problems plus 40 legacy seed problems (680 real problems). The 65 new slugs and LeetCode numbers are distinct from the baseline and from one another.
- New set: **56 Easy, 9 Medium, 0 Hard**. No difficulty quota was imposed. Selection across public problem pages favored straightforward problems, so this set is **not a uniform random sample** of the remaining LeetCode catalog. Sol review should consider whether that selection bias is acceptable before finalization.
- The 65 original, approach-neutral task restatements, official example inputs and outputs, constraints, source URLs, and permission notes are in `backend/catalog/facts_745/*.json`. There are 164 examples and 186 constraint entries in total. The factual inputs were prepared by manual review of public official problem pages, without an automated LeetCode collection endpoint. Each file has `descriptionSourceType: curated_restatement`, a source URL, and a permission note that does not claim a LeetCode redistribution license.
- All factual inputs have four submission shells. Python, JavaScript, and Java shells passed local syntax/compilation checks (65 per language). No local C++ compiler was available, so the 65 C++ shells were **not compiled**. Public page text did not expose the interactive editor's canonical code panes; exact four-language entry points still warrant independent confirmation in Sol review. A shell compiling does not establish that its method signature matches LeetCode.

## Luna generation and checkpoints

The existing Editorial Generator ran through the ChatGPT-authenticated local Codex CLI with `LEETCOACH_EDITORIAL_MODEL=gpt-6-luna` and `LEETCOACH_EDITORIAL_EFFORT=high`. The generator's previous `gpt-5.6-sol` / `medium` defaults remain unchanged when these variables are unset. All 65 calls succeeded on the first attempt; **0 retries, 0 timeouts, 0 failures, and 0 unknown-usage attempts**. There are 72 generated approaches in the 65 drafts. Drafts remain `provenance.reviewed: false` and are rejected by the importer until explicitly approved.

| Recorded usage across 65 calls | Tokens |
| --- | ---: |
| Input | 913,811 |
| Cached input (included in input) | 470,656 |
| Output | 35,442 |
| Reasoning output (included in output) | 15,810 |

The checkpoint files retain per-attempt status, input fingerprint, and available usage. The generator's `report.md` lists all 65 problem-level outcomes. The unedited, assembled Luna draft JSONs are preserved individually. I also reconstructed the 65 normalized structured editorial payloads from those drafts and verified that passing each payload through the existing assembly function reproduces its saved draft exactly. The original transient Codex event stream and original response bytes were discarded by the established generator and cannot be recovered; the reconstructed payloads preserve the editorial content, not the original serialization.

## Deterministic validation

| Check | Result |
| --- | --- |
| Reviewed fact-file loader | 65/65 PASS |
| Existing importer structural validation for each draft | 65/65 PASS |
| Exact factual spec fields and related cards carried from source | 65/65 PASS |
| Input fingerprint matches the draft checkpoint | 65/65 PASS |
| Reconstructed editorial payload reassembles to saved draft | 65/65 PASS |
| New slug/number distinct from approved JSON and legacy seeds | 65/65 PASS |
| Draft review gate remains false | 65/65 PASS |
| Python syntax / JavaScript syntax / Java compilation | 65/65 each PASS |
| Editorial Generator regression suite | 7/7 PASS in 73.958 seconds |
| `git diff --check` | PASS |
| C++ shell compilation | NOT RUN: no local compiler |
| Independent algorithm, complexity, related-card, and teaching review | NOT RUN: Phase 2 Sol task |
| Policy 9 generation, live Groq, production import | NOT RUN: outside Phase 1 |

The facts-parity check uses the existing `FACT_FIELDS` list and importer validator. It checks that draft facts and related metadata match their inputs, not that generated editorial is mathematically correct. The original 680 catalog and production SQLite database were not modified.

## Remaining issues for Phase 2

1. Review all 65 Luna approaches, complexity explanations, Thinking Steps, Recognition Signals, and related cards independently with Sol. Fix substantive issues only in staged copies, preserving these drafts.
2. Confirm the exact four-language editor signatures where public page text did not expose them, and compile the C++ shells in an environment with a compiler.
3. Resolve the selected set's Easy-heavy bias if broader coverage was intended. One related card currently uses the public page's current **Medium** difficulty for [Add Binary](https://leetcode.com/problems/add-binary/), while LeetCoach's older catalog still labels that existing problem Easy; reconcile this during editorial review without changing the old catalog in Phase 1.
4. Keep all new drafts unapproved. No production import, Sol review, Groq call, commit, or push occurred in this phase.

## Paths and resume commands

- Facts: `backend/catalog/facts_745/*.json`
- Unedited Luna drafts: `backend/catalog/drafts/pilot_745/*.json`
- Reconstructed normalized editorial payloads: `backend/catalog/drafts/pilot_745/.editorial_payloads/*.json`
- Per-call usage and fingerprints: `backend/catalog/drafts/pilot_745/.checkpoints/*.json`
- Generator outcomes: `backend/catalog/drafts/pilot_745/report.md`
- Local formatting and verification helpers: `backend/catalog/drafts/pilot_745/build_facts.py`, `verify_phase1.py`, `check_shells.py`, `reconstruct_editorial.py` (all in the ignored draft directory)

From `backend/`, a resumed generator invocation will skip all 65 fingerprint-matched drafts without another model call:

```powershell
$env:LEETCOACH_EDITORIAL_MODEL='gpt-6-luna'
$env:LEETCOACH_EDITORIAL_EFFORT='high'
py -B -m app.editorial_generator --input-dir catalog/facts_745 --output-dir catalog/drafts/pilot_745
```

Phase 2 should review the existing drafts rather than rerun Luna generation.
