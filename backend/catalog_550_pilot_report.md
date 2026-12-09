# LeetCoach 485→550 Catalog Pilot Report

Date: 2026-11-29 (America/Los_Angeles)

## Outcome

The pilot is complete and ready for approval review. It adds exactly 65 staged problems to the disposable catalog plan, producing 550 real problems and 2,200 real-problem language templates without modifying the live SQLite database.

- Baseline confirmed: 40 legacy seed problems + 445 approved JSON problems = 485 real problems.
- Selection: exactly 13 Easy, 39 Medium, and 13 Hard problems; all 65 slugs and LeetCode numbers are unique against the existing catalog.
- Editorial coverage: 104 canonical approaches total (26 problems with one approach and 39 with two), with exactly one primary approach per problem.
- Source preparation: every official public problem page was individually reviewed for identity, all visible examples and constraints, task-specific rules/follow-ups, and four language entry points. Facts use original restatements, record the official URL, and make no redistribution-license claim. No automated LeetCode scraping or GraphQL collection was used.
- Generation: 65/65 first-pass Codex CLI calls succeeded with `gpt-5.6-sol`, Medium reasoning, and local ChatGPT authentication.
- Review: all 65 staged records passed independent algorithm, complexity, constraint, recursion-depth, overflow, interface, teaching-quality, and related-card review.
- Approval state: every file in `catalog/staged_550/` remains `provenance.reviewed: false`.
- Main database: unchanged at SHA-256 `AE1BDB63D64C86DB81FFFB60B61A4D9D529E0D9BB31ACBA041D1080AF849D1C7`.
- No Groq calls, standalone OpenAI API calls, catalog approval/import, commit, or push occurred.

## Selected problems and editorial review

Every row also received a reviewed, problem-specific related-problem card; the generic category placeholders from factual preparation were not retained. “No algorithm change” means the generated approaches, complexities, steps, and recognition signals were accepted after review, apart from that related-card improvement.

| # | Problem | Difficulty | Primary category | Review result / substantive correction |
| ---: | --- | --- | --- | --- |
| 1305 | All Elements in Two Binary Search Trees | Medium | Binary Search Tree Inorder Traversal | Made both traversals iterative for 5,000-node skew safety. |
| 1344 | Angle Between Hands of a Clock | Medium | Math | No algorithm change after review. |
| 1382 | Balance a Binary Search Tree | Medium | Tree Traversal and Divide and Conquer | Made inorder collection iterative; rebuild depth remains logarithmic. |
| 1094 | Car Pooling | Medium | Prefix Sum | No algorithm change after review. |
| 1346 | Check If N and Its Double Exist | Easy | Hash Set | No algorithm change after review. |
| 1401 | Circle and Rectangle Overlapping | Medium | Geometry | No algorithm change after review. |
| 1425 | Constrained Subsequence Sum | Hard | Monotonic Queue | No algorithm change after review. |
| 1290 | Convert Binary Number in a Linked List to Integer | Easy | Place-Value Accumulation | No algorithm change after review. |
| 1109 | Corporate Flight Bookings | Medium | Difference Array | No algorithm change after review. |
| 1575 | Count All Possible Routes | Hard | Dynamic Programming | No algorithm change after review. |
| 1448 | Count Good Nodes in Binary Tree | Medium | Tree Traversal with State | Made BFS primary and both traversals iterative for 100,000-node safety. |
| 1351 | Count Negative Numbers in a Sorted Matrix | Easy | Monotonic Matrix Traversal | No algorithm change after review. |
| 1248 | Count Number of Nice Subarrays | Medium | Prefix Sum / Frequency Count | No algorithm change after review. |
| 1277 | Count Square Submatrices with All Ones | Medium | Dynamic Programming | No algorithm change after review. |
| 1462 | Course Schedule IV | Medium | Transitive Closure | Shortened two accidental sentence-length pattern labels. |
| 1302 | Deepest Leaves Sum | Medium | Breadth-First Search | No algorithm change after review. |
| 1396 | Design Underground System | Medium | Hash Maps | Replaced a shortened synthetic example with both verified interface examples. |
| 1657 | Determine if Two Strings Are Close | Medium | Counting / Invariants | No algorithm change after review. |
| 1424 | Diagonal Traverse II | Medium | Grouping by Invariant | No algorithm change after review. |
| 1418 | Display Table of Food Orders in a Restaurant | Medium | Hash-Map Aggregation | No algorithm change after review. |
| 2011 | Final Value of Variable After Performing Operations | Easy | Simulation | No algorithm change after review. |
| 1295 | Find Numbers with Even Number of Digits | Easy | Range Classification | No algorithm change after review. |
| 1642 | Furthest Building You Can Reach | Medium | Greedy / Min-Heap | No algorithm change after review. |
| 1306 | Jump Game III | Medium | Graph Reachability | Replaced recursive secondary DFS with BFS for 50,000-index safety. |
| 1643 | Kth Smallest Instructions | Hard | Combinatorial Greedy | No algorithm change after review. |
| 860 | Lemonade Change | Easy | Greedy | No algorithm change after review. |
| 1367 | Linked List in Binary Tree | Medium | KMP / Tree Traversal | Corrected the KMP bound with a value-domain automaton and iterative tree traversal. |
| 1405 | Longest Happy String | Medium | Greedy / Max-Heap | No algorithm change after review. |
| 1323 | Maximum 69 Number | Easy | Greedy | No algorithm change after review. |
| 1594 | Maximum Non Negative Product in a Matrix | Medium | Dynamic Programming | Added 64-bit and apply-modulo-last guidance. |
| 1561 | Maximum Number of Coins You Can Get | Medium | Greedy | No algorithm change after review. |
| 1235 | Maximum Profit in Job Scheduling | Hard | Weighted Interval Scheduling | Replaced O(n)-depth memoized recursion with bottom-up suffix DP. |
| 1349 | Maximum Students Taking Exam | Hard | Bitmask DP | No algorithm change after review. |
| 1595 | Minimum Cost to Connect Two Groups of Points | Hard | Bitmask DP | No algorithm change after review. |
| 1647 | Minimum Deletions to Make Character Frequencies Unique | Medium | Greedy Frequency Assignment | Shortened two accidental sentence-length pattern labels. |
| 1312 | Minimum Insertion Steps to Make a String Palindrome | Hard | Dynamic Programming | No algorithm change after review. |
| 1671 | Minimum Number of Removals to Make Mountain Array | Hard | Longest Increasing Subsequence | No algorithm change after review. |
| 1326 | Minimum Number of Taps to Open to Water a Garden | Hard | Greedy Interval Coverage | No algorithm change after review. |
| 1557 | Minimum Number of Vertices to Reach All Nodes | Medium | Graph Degree Analysis | No algorithm change after review. |
| 1658 | Minimum Operations to Reduce X to Zero | Medium | Sliding Window | No algorithm change after review. |
| 1249 | Minimum Remove to Make Valid Parentheses | Medium | Greedy Filtering | No algorithm change after review. |
| 1443 | Minimum Time to Collect All Apples in a Tree | Medium | Tree Postorder | Replaced O(n)-depth recursion with iterative parent/postorder traversal. |
| 1266 | Minimum Time Visiting All Points | Easy | Greedy / Geometry | No algorithm change after review. |
| 1254 | Number of Closed Islands | Medium | Flood Fill | No algorithm change after review. |
| 1530 | Number of Good Leaf Nodes Pairs | Medium | Tree Dynamic Programming | Replaced borderline 1,024-depth recursion with iterative postorder. |
| 1404 | Number of Steps to Reduce a Number in Binary Representation to One | Medium | Greedy | No algorithm change after review. |
| 1342 | Number of Steps to Reduce a Number to Zero | Easy | Simulation | No algorithm change after review. |
| 1358 | Number of Substrings Containing All Three Characters | Medium | Sliding Window | No algorithm change after review. |
| 1573 | Number of Ways to Split a String | Medium | Combinatorial Counting | No algorithm change after review. |
| 1269 | Number of Ways to Stay in the Same Place After Some Steps | Hard | Dynamic Programming | No algorithm change after review. |
| 1278 | Palindrome Partitioning III | Hard | Dynamic Programming | Shortened pattern labels and linked the directly related partition problem. |
| 1104 | Path In Zigzag Labelled Binary Tree | Medium | Tree-Level Arithmetic | No algorithm change after review. |
| 1457 | Pseudo-Palindromic Paths in a Binary Tree | Medium | Bitmask Tree Traversal | Made both approaches iterative for 100,000-node safety. |
| 1209 | Remove All Adjacent Duplicates in String II | Medium | Stack | No algorithm change after review. |
| 1299 | Replace Elements with Greatest Element on Right Side | Easy | Reverse Scan / Greedy | Shortened an accidental sentence-length pattern label. |
| 1416 | Restore The Array | Hard | Dynamic Programming | Shortened an accidental sentence-length pattern label. |
| 1648 | Sell Diminishing-Valued Colored Balls | Medium | Greedy | Added wide-integer and modulo guidance to both approaches. |
| 1293 | Shortest Path in a Grid with Obstacles Elimination | Hard | BFS with State | No algorithm change after review. |
| 1202 | Smallest String With Swaps | Medium | Union-Find | Made the graph-component traversal explicitly iterative. |
| 1146 | Snapshot Array | Medium | Version History / Binary Search | No algorithm change after review. |
| 1356 | Sort Integers by The Number of 1 Bits | Easy | Decorate–Sort–Undecorate | No algorithm change after review. |
| 1281 | Subtract the Product and Sum of Digits of an Integer | Easy | Digit Processing | No algorithm change after review. |
| 1315 | Sum of Nodes with Even-Valued Grandparent | Medium | Tree Traversal with Ancestor State | Made DFS iterative for 10,000-node skew safety. |
| 804 | Unique Morse Code Words | Easy | Hashing | No algorithm change after review. |
| 1361 | Validate Binary Tree Nodes | Medium | Graph Validation | No algorithm change after review. |

## Generator usage and checkpoints

The generator ran from approximately 19:21:59 to 19:36:57 local time (about 14 minutes 58 seconds). Every generation used the requested local Codex CLI model and authentication; no provider fallback was used.

| Metric | Result |
| --- | ---: |
| Successful calls | 65 |
| First-pass success rate | 65/65 (100%) |
| Retries | 0 |
| Failures | 0 |
| Timeouts | 0 |
| Calls with unknown usage | 0 |
| Input tokens | 1,042,221 |
| Cached input tokens (subset of input) | 821,120 |
| Output tokens | 35,142 |
| Reasoning output tokens | 6,473 |
| Average input tokens per problem | 16,034.2 |
| Average cached input tokens per problem | 12,632.6 |
| Average output tokens per problem | 540.6 |
| Average reasoning tokens per problem | 99.6 |

All 65 raw drafts and all 65 checkpoint files are preserved. After generation, the reviewed timestamps were normalized to the equivalent UTC instant so SQLite repeat imports compare exactly. The Underground System examples and the reviewed related metadata were also corrected. Consequently, the original checkpoint fingerprints are intentionally historical relative to the corrected facts; the drafts were reviewed and staged directly rather than unnecessarily regenerated.

## Automated verification

| Check | Result |
| --- | --- |
| Fact files / unique slugs / unique numbers | PASS — 65 / 65 / 65 |
| Difficulty distribution | PASS — Easy 13, Medium 39, Hard 13 |
| Staged importer validation | PASS — 65 records, all unapproved |
| Factual parity | PASS — all protected `FACT_FIELDS`, examples, constraints, templates, and reviewed related metadata match facts |
| Exactly one primary approach | PASS — all 65 |
| Submission shells | PASS — Python 65, JavaScript 65, Java 65, C++ 65 (260 total) |
| Disposable import plan | PASS — 65 creates, 0 updates, 0 child deletions |
| Disposable imported totals | PASS — 550 problems, 2,200 templates |
| Existing-catalog preservation | PASS — snapshot of all prior 485 problems and children unchanged |
| Repeat import | PASS — 65 unchanged, 0 creates, 0 updates |
| SQLite foreign keys | PASS — `PRAGMA foreign_key_check` empty |
| New API routes | PASS — all 65 problem routes and all 65 related routes returned 200 |
| Language contexts | PASS — 260/260 contexts resolve the canonical primary approach and requested template |
| Mocked Policy 9 | PASS — representative C++ linked-guidance request returned policy 9 with one mocked provider call |
| Focused pilot test | PASS — 1/1 |
| Full backend suite | PASS — 162 tests in 217.097 seconds |
| Frontend suite | PASS — 104 tests across 6 files |
| Frontend production build | PASS — TypeScript and Vite build |
| `git diff --check` | PASS |
| Main SQLite database | PASS — still 485 catalog problems + 2 preserved synthetic rows; 1,948 physical templates; SHA unchanged |

The shell checks validate syntax and declared interfaces only. They do not execute generated solutions or prove future Policy 9 Full Solution correctness.

## Historical regression preparation

No historical approved-count expectation was changed during this pilot. The current approved JSON count remains 445, and staged files are outside `catalog/problems/`, so earlier milestone reconstruction tests remain valid.

During a future approved 550 finalization, the minimal required test changes are:

1. Change approved JSON expectations from 445 to 510.
2. Add `staged_550` to the later-batch exclusions used by historical 50/110/160/225/290/355/420/485 milestone reconstruction tests.
3. Convert the 550 pilot test to verify the approved copy while reconstructing the 485 baseline by excluding these 65 slugs.

No importer or runtime refactor is required.

## Remaining limitations

- The official pages were manually reviewed, but LeetCode supplies no redistribution license for its statements. Stored task text and explanations are original restatements; provenance does not claim otherwise.
- Submission contracts were reconstructed from the reviewed public interfaces and compile/syntax checked locally. Shell checks do not establish behavioral correctness.
- Editorial algorithms were independently reviewed, but no live Policy 9 generation or Full Solution execution was performed in this phase.
- Related cards intentionally point only to already supported catalog problems. Their pedagogical ordering can still evolve without affecting problem correctness.
- Raw checkpoint fingerprints predate the UTC normalization and review corrections. They remain useful usage/history artifacts, not current-fact resume keys.

## Files to review

- Reviewed factual inputs: `backend/catalog/facts_550/` (65 JSON files)
- Corrected, unapproved staged records: `backend/catalog/staged_550/` (65 JSON files)
- Preserved raw drafts: `backend/catalog/drafts/pilot_550/` (ignored local artifacts)
- Preserved usage checkpoints: `backend/catalog/drafts/pilot_550/.checkpoints/` (ignored local artifacts)
- Generator report: `backend/catalog/drafts/pilot_550/report.md` (ignored local artifact)
- Pilot regression test: `backend/tests/test_catalog_pilot_550.py`
- This report: `backend/catalog_550_pilot_report.md`

The batch stops here for approval. Nothing has been copied into `backend/catalog/problems/` or imported into `backend/leetcoach.db`.
