# LeetCoach 550→615 catalog pilot

Date: 2026-12-08 (America/Los_Angeles)

## Outcome

The pilot completed successfully. Exactly 65 new problems were prepared, generated with the existing ChatGPT-authenticated Codex CLI, independently reviewed, corrected where necessary, and staged without approval. The batch contains exactly 13 Easy, 39 Medium, and 13 Hard problems. All staged records retain `provenance.reviewed: false`.

Phase A was already complete and was verified rather than repeated:

- Catalog commit: `df3352348529474d5717f1ce26996549eb6b71d3`
- Finalization-report commit: `e89ac1f870bb0d028afd6830c372967eae2818f5`
- `master` and `origin/master` both pointed to the report commit before this pilot began.
- Approved baseline: 510 JSON records plus 40 legacy seed records, or 550 real problems.
- Local FastAPI database remained at 552 physical problem rows and 2,208 physical templates, including the two preserved synthetic rows.

Phase B did not modify the real FastAPI database, approve records, commit, or push.

## Selection and editorial review

Every factual input records its individually reviewed official problem URL and original-restatement provenance. Titles, numbers, difficulties, rules, examples, constraints, and four judge interfaces were retained unchanged by editorial generation. Related cards point to valid known problem identities and are recommendations, not a claim that the related problem is supported locally.

| # | Problem | Difficulty | Primary pattern | Review outcome |
| ---: | --- | --- | --- | --- |
| 872 | Leaf-Similar Trees | Easy | Tree Traversal | Pass |
| 867 | Transpose Matrix | Easy | Matrix Traversal | Pass |
| 896 | Monotonic Array | Easy | Linear Scan | Pass |
| 897 | Increasing Order Search Tree | Easy | Inorder Traversal | Pass |
| 965 | Univalued Binary Tree | Easy | Tree Traversal | Pass |
| 1002 | Find Common Characters | Easy | Counting | Pass |
| 1021 | Remove Outermost Parentheses | Easy | Depth Counter | Corrected overlong pattern label |
| 1018 | Binary Prefix Divisible By 5 | Easy | Modular Arithmetic | Pass |
| 1051 | Height Checker | Easy | Counting Sort | Pass |
| 1071 | Greatest Common Divisor of Strings | Easy | String Periodicity + GCD | Pass |
| 1089 | Duplicate Zeros | Easy | Two Pointers | Pass; in-place requirement retained |
| 1122 | Relative Sort Array | Easy | Counting Sort | Pass |
| 1232 | Check If It Is a Straight Line | Easy | Geometry / Cross Product | Corrected overlong pattern label |
| 930 | Binary Subarrays With Sum | Medium | Sliding Window | Pass |
| 948 | Bag of Tokens | Medium | Greedy | Pass |
| 950 | Reveal Cards In Increasing Order | Medium | Sorting + Simulation | Pass |
| 954 | Array of Doubled Pairs | Medium | Greedy + Frequency Map | Pass |
| 957 | Prison Cells After N Days | Medium | Finite-State Simulation | Pass |
| 967 | Numbers With Same Consecutive Differences | Medium | Backtracking | Pass |
| 974 | Subarray Sums Divisible by K | Medium | Prefix Sum | Pass |
| 998 | Maximum Binary Tree II | Medium | Tree Traversal | Pass |
| 1004 | Max Consecutive Ones III | Medium | Sliding Window | Corrected overlong pattern label |
| 1010 | Pairs of Songs With Total Durations Divisible by 60 | Medium | Modular Counting | Pass |
| 1023 | Camelcase Matching | Medium | Greedy Sequence Matching | Corrected time wording; restored third official example and exact constraints |
| 1026 | Maximum Difference Between Node and Ancestor | Medium | Tree DFS | Pass |
| 1027 | Longest Arithmetic Subsequence | Medium | Dynamic Programming | Pass |
| 1034 | Coloring A Border | Medium | Graph Traversal | Restored third official example and explicit dimension/index constraints |
| 1035 | Uncrossed Lines | Medium | Dynamic Programming | Pass |
| 1040 | Moving Stones Until Consecutive II | Medium | Sorting + Sliding Window | Pass; trapped-endpoint exception retained |
| 1049 | Last Stone Weight II | Medium | 0/1 Knapsack | Pass |
| 1052 | Grumpy Bookstore Owner | Medium | Sliding Window | Pass |
| 1053 | Previous Permutation With One Swap | Medium | Greedy | Pass; duplicate-swap rule retained |
| 1081 | Smallest Subsequence of Distinct Characters | Medium | Monotonic Stack | Corrected overlong pattern label |
| 1129 | Shortest Path with Alternating Colors | Medium | BFS with Color State | Pass |
| 1123 | Lowest Common Ancestor of Deepest Leaves | Medium | Postorder DFS | Pass |
| 1138 | Alphabet Board Path | Medium | Coordinate Simulation | Corrected overlong pattern label; partial `z` row handled |
| 1140 | Stone Game II | Medium | Dynamic Programming | Pass |
| 1155 | Number of Dice Rolls With Target Sum | Medium | Dynamic Programming | Pass; modulo retained |
| 1161 | Maximum Level Sum of a Binary Tree | Medium | Breadth-First Search | Corrected overlong pattern label |
| 1162 | As Far from Land as Possible | Medium | Multi-source BFS | Pass |
| 1171 | Remove Zero Sum Consecutive Nodes from Linked List | Medium | Prefix Sum | Pass |
| 1186 | Maximum Subarray Sum with One Deletion | Medium | Dynamic Programming | Corrected overlong pattern label; nonempty result retained |
| 1201 | Ugly Number III | Medium | Binary Search + Inclusion/Exclusion | Restored third official example and product-bound constraint |
| 1219 | Path with Maximum Gold | Medium | Backtracking | Corrected overlong pattern label |
| 1222 | Queens That Can Attack the King | Medium | Directional Scan | Pass |
| 1233 | Remove Sub-Folders from the Filesystem | Medium | Sorting | Pass; path-separator boundary retained |
| 1239 | Maximum Length of a Concatenated String with Unique Characters | Medium | Bitmask Backtracking | Pass |
| 1291 | Sequential Digits | Medium | Enumeration | Pass |
| 1267 | Count Servers that Communicate | Medium | Counting | Pass |
| 1261 | Find Elements in a Contaminated Binary Tree | Medium | Tree Traversal + Hash Set | Restored third example, contaminated-value rule, height, and call bounds |
| 1020 | Number of Enclaves | Medium | Boundary Flood Fill | Pass |
| 1007 | Minimum Domino Rotations For Equal Row | Medium | Candidate Reduction | Pass |
| 964 | Least Operators to Express Number | Hard | Digit DP | Pass; expression restrictions retained |
| 975 | Odd Even Jump | Hard | Monotonic Stack + DP | Corrected overlong pattern label; tie-breaking reviewed |
| 987 | Vertical Order Traversal of a Binary Tree | Hard | Traversal + Sorting | Pass; row/value tie ordering retained |
| 1028 | Recover a Tree From Preorder Traversal | Hard | Parsing + Stack | Corrected overlong pattern label; single-child rule retained |
| 1044 | Longest Duplicate Substring | Hard | Suffix Automaton | Corrected overlong pattern label; overlapping occurrences allowed |
| 1092 | Shortest Common Supersequence | Hard | LCS + Reconstruction | Pass |
| 1125 | Smallest Sufficient Team | Hard | Subset DP | Pass |
| 1147 | Longest Chunked Palindrome Decomposition | Hard | Greedy / Two Pointers | Pass |
| 1187 | Make Array Strictly Increasing | Hard | Dynamic Programming | Pass |
| 1203 | Sort Items by Groups Respecting Dependencies | Hard | Hierarchical Topological Sort | Pass; group-contiguity rule retained |
| 1223 | Dice Roll Simulation | Hard | Dynamic Programming | Pass; per-face consecutive limits retained |
| 1240 | Tiling a Rectangle with the Fewest Squares | Hard | Backtracking + State Compression | Pass |
| 1289 | Minimum Falling Path Sum II | Hard | Dynamic Programming | Pass; different-column rule retained |

Independent review resulted in 12 narrow staged editorial corrections: 11 generated pattern fields were shortened to canonical labels, and Camelcase Matching's complexity sentence was corrected. A second comparison with the official pages restored omitted example or constraint facts for Camelcase Matching, Coloring A Border, Find Elements in a Contaminated Binary Tree, and Ugly Number III. The corrected facts were synchronized into the staged copies without changing generated algorithms or raw drafts. All 65 staged files again passed exact factual parity afterward. The remaining generated approaches and complexity claims were judged valid at the documented constraints.

## Generator run and usage

- Authentication: local ChatGPT Codex CLI (`codex login status` reported `Logged in using ChatGPT`)
- Model: `gpt-5.6-sol`
- Reasoning effort: `medium`
- Calls: 65 successful, 0 failed, 0 stale, 0 skipped
- Retries/timeouts: 0
- Attempts with unknown usage: 0
- Wall-clock draft span: 891.9 seconds (14m 51.9s)
- Input tokens: 1,109,863 (17,074.8/problem average)
- Cached input tokens: 903,168 (13,894.9/problem average)
- Uncached input tokens: 206,695 (3,179.9/problem average)
- Output tokens: 34,689 (533.7/problem average)
- Reasoning output tokens: 6,898 (106.1/problem average)

All usage is persisted per call under `.checkpoints`; the aggregate is reproduced by the generator's ignored `report.md`. No Groq or standalone OpenAI API call was made.

## Verification

### Catalog and importer

- 65 factual inputs, 65 raw drafts, 65 checkpoints, and 65 staged records.
- Factual parity: all immutable `FACT_FIELDS` match `facts_615` exactly.
- Provenance: all facts are reviewed inputs; all staged records are explicitly unapproved.
- Every staged problem has 1–2 approaches and exactly one canonical primary approach.
- Disposable database plan: 65 creates, 0 updates, 0 child deletions.
- Disposable database result: 615 problems and 2,460 language templates.
- Existing 550 problems and owned child records matched the pre-import snapshot after import.
- Second import: 65 unchanged, 0 creates, 0 updates.
- `PRAGMA foreign_key_check`: clean.
- Problem-analysis routes: 65/65 HTTP 200.
- Related-problem routes: 65/65 HTTP 200.
- Four-language context lookups: 260/260 passed.
- Mocked Policy 9 linked-guidance integration: passed; no provider network call.

### Submission shells

- Python AST: 65/65 PASS.
- Java compilation: 65/65 PASS.
- JavaScript `node --check`: 65/65 PASS.
- C++: 65/65 `NOT_RUN` because native `g++` is unavailable on this device.

These checks validate submission-shell syntax and entry-point shape. They do not validate a generated Full Solution or prove algorithm correctness.

### Regression suites

- Focused 615 pilot regression after editorial corrections: 1/1 PASS.
- Backend: 163/163 PASS in 313.837 seconds.
- Frontend: 104/104 PASS.
- Frontend production build: PASS (`tsc && vite build`).
- `git diff --check`: PASS.
- No live Groq call was made. Evaluation tests that print a “real request” count use injected fake clients.

### Real database protection

The real FastAPI SQLite database was opened read-only after the pilot:

- 552 physical problems (550 real + 2 synthetic)
- 2,208 physical templates (2,200 real + 8 synthetic)
- integrity check: `ok`
- foreign-key check: clean

No Phase B operation applied the staged catalog to this database.

## Historical regression preparation

No approved-count assertion was changed during the pilot: the approved JSON count remains 510. A focused `test_catalog_pilot_615.py` was added to reconstruct the approved 550 baseline and exercise the unapproved batch in a disposable database.

At a future 615 finalization, the minimal maintenance is:

1. Change approved JSON expectations from 510 to 575.
2. Exclude the 65 `staged_615` slugs when historical 50/110/160/225/290/355/420/485/550 tests reconstruct their earlier baselines.
3. Adapt the 615 test to compare approved copies with the preserved unapproved staged files and reconstruct the 550 baseline by excluding these 65 slugs.

No historical assertion was weakened or changed prematurely.

## Artifacts

- Reviewed facts: `backend/catalog/facts_615/`
- Raw Codex drafts: `backend/catalog/drafts/pilot_615/*.json` (ignored)
- Per-call checkpoints: `backend/catalog/drafts/pilot_615/.checkpoints/` (ignored)
- Generator usage report: `backend/catalog/drafts/pilot_615/report.md` (ignored)
- One-use facts formatter: `backend/catalog/drafts/pilot_615/build_facts.py` (ignored)
- Staged review correction record: `backend/catalog/drafts/pilot_615/review_corrections.py` (ignored)
- Reviewed-but-unapproved records: `backend/catalog/staged_615/`
- Disposable regression: `backend/tests/test_catalog_pilot_615.py`

## Limitations and review gate

- C++ shells were not compiled locally because `g++` is unavailable; their contracts were structurally reviewed but remain uncompiled.
- No Policy 9 Full Solution was generated or executed for the new problems.
- Four original raw-draft fingerprints now describe the pre-correction factual inputs. Their corrected staged records match the reviewed facts, and the raw history was intentionally preserved instead of spending four unnecessary regeneration calls.
- Source descriptions and explanations are original restatements; provenance does not claim a redistribution license for LeetCode wording.
- The staged records remain unapproved and were not imported, committed, or pushed. Explicit approval is still required before finalization.
