# Catalog Importer / Editorial Generator 110-to-160 pilot

This is the historical preapproval pilot report. The project owner subsequently accepted the completed Codex review and approved all 50 records; see `catalog_160_finalization_report.md` for the final import and current catalog state. The preserved raw checkpoints with four stale original fingerprints were intentionally not regenerated.

## Scope and source review

This batch adds 50 distinct candidate problems: **10 Easy, 30 Medium, and 10 Hard**. Each official public problem page was reviewed individually on November 26, 2026. `catalog/facts_160/` contains original task restatements, factual examples and constraints, mandatory versus optional complexity rules, reconstructed four-language submission contracts, and provenance. No automated collection, LeetCode solution copying, Groq call, standalone OpenAI API call, or main-database import occurred. No redistribution license is claimed.

The Editorial Generator used the locally ChatGPT-authenticated Codex CLI with `gpt-5.6-sol` and Medium reasoning. All staged records remain `provenance.reviewed: false` pending project-owner approval.

## Selection and editorial review

| # | Problem | Difficulty | Category | Editorial review result |
| ---: | --- | --- | --- | --- |
| 4 | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | Hard | Binary search | Accepted partition search; required `O(log(m+n))` bound preserved. |
| 10 | [Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | Hard | Dynamic programming | Accepted bottom-up and memoized approaches; full-match and `*` semantics checked. |
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Easy | Strings | Accepted two linear scanning variants. |
| 31 | [Next Permutation](https://leetcode.com/problems/next-permutation/) | Medium | Arrays / greedy | Accepted rightmost-pivot method; in-place constant-space rule preserved. |
| 32 | [Longest Valid Parentheses](https://leetcode.com/problems/longest-valid-parentheses/) | Hard | Stack / two pointers | Accepted stack and two-direction counter methods. |
| 40 | [Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | Medium | Backtracking | Accepted sorted and frequency-count backtracking; duplicate control checked. |
| 41 | [First Missing Positive](https://leetcode.com/problems/first-missing-positive/) | Hard | In-place indexing | Accepted index placement; mandatory linear-time and constant-space bounds preserved. |
| 43 | [Multiply Strings](https://leetcode.com/problems/multiply-strings/) | Medium | Math / strings | Accepted digit-array multiplication; no integer conversion or BigInteger use. |
| 44 | [Wildcard Matching](https://leetcode.com/problems/wildcard-matching/) | Hard | Greedy / dynamic programming | Corrected greedy worst-case time to `O(nm)`; retained rolling DP. |
| 45 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Medium | Greedy | Retained linear greedy level boundaries; removed the unrealistic `O(n²)` secondary method for `n=10,000`. |
| 46 | [Permutations](https://leetcode.com/problems/permutations/) | Medium | Backtracking | Accepted recursive and iterative generation. |
| 47 | [Permutations II](https://leetcode.com/problems/permutations-ii/) | Medium | Backtracking | Accepted sorted-skip and frequency-map duplicate handling. |
| 63 | [Unique Paths II](https://leetcode.com/problems/unique-paths-ii/) | Medium | Grid dynamic programming | Accepted 1D and 2D DP; obstacle and blocked-start behavior checked. |
| 64 | [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | Medium | Grid dynamic programming | Accepted 1D and 2D DP. |
| 68 | [Text Justification](https://leetcode.com/problems/text-justification/) | Hard | Greedy / strings | Accepted greedy packing; restored the third official example omitted from the first fact draft. |
| 77 | [Combinations](https://leetcode.com/problems/combinations/) | Medium | Backtracking | Accepted increasing-order generation and pruning. |
| 83 | [Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) | Easy | Linked list | Accepted iterative and bounded recursive variants. |
| 85 | [Maximal Rectangle](https://leetcode.com/problems/maximal-rectangle/) | Hard | Monotonic stack | Accepted histogram-stack and column-boundary methods. |
| 92 | [Reverse Linked List II](https://leetcode.com/problems/reverse-linked-list-ii/) | Medium | Linked list | Accepted one-pass head insertion and detach/reconnect variants. |
| 114 | [Flatten Binary Tree to Linked List](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/) | Medium | Trees / pointer rewiring | Retained constant-space predecessor rewiring; removed recursion that could exceed stack limits at 2,000 nodes. |
| 130 | [Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | Medium | Graph / grid | Retained iterative border BFS; removed recursive DFS that can reach 40,000 frames. |
| 134 | [Gas Station](https://leetcode.com/problems/gas-station/) | Medium | Greedy | Accepted candidate-reset and minimum-prefix arguments. |
| 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Medium | Linked list / hashing | Accepted interleaving and map approaches; fixed the standalone C++ shell include. |
| 148 | [Sort List](https://leetcode.com/problems/sort-list/) | Medium | Linked list / merge sort | Accepted bottom-up primary satisfying the optional constant-space target; retained logarithmic-stack top-down variant. |
| 152 | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Medium | Dynamic programming | Accepted max/min ending products and bidirectional scan; 32-bit guarantee checked. |
| 189 | [Rotate Array](https://leetcode.com/problems/rotate-array/) | Medium | Arrays | Accepted in-place three reversals and auxiliary-array baseline. |
| 202 | [Happy Number](https://leetcode.com/problems/happy-number/) | Easy | Cycle detection | Accepted Floyd and visited-set approaches. |
| 205 | [Isomorphic Strings](https://leetcode.com/problems/isomorphic-strings/) | Easy | Hashing / strings | Accepted bidirectional mapping and last-seen pattern methods. |
| 210 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Medium | Graph / topological sort | Retained Kahn BFS; removed recursive DFS that can exceed Python's stack at 2,000 courses. |
| 212 | [Word Search II](https://leetcode.com/problems/word-search-ii/) | Hard | Trie / backtracking | Retained trie-guided search; removed per-word search as unrealistic for 30,000 words. |
| 219 | [Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii/) | Easy | Sliding window / hashing | Accepted last-seen and active-window methods, including `k=0`. |
| 221 | [Maximal Square](https://leetcode.com/problems/maximal-square/) | Medium | Grid dynamic programming | Accepted rolling and full-table DP. |
| 236 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Medium | Trees | Retained iterative parent map; removed a potentially 100,000-frame recursive approach. |
| 268 | [Missing Number](https://leetcode.com/problems/missing-number/) | Easy | Bit manipulation | Accepted XOR and bounded arithmetic methods; optional `O(1)`-space follow-up preserved. |
| 287 | [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | Medium | Cycle detection | Accepted Floyd primary and value-range binary search; mandatory no-mutation/constant-space rule preserved. |
| 295 | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Hard | Heaps / design | Accepted two heaps and sorted-array baseline; fixed the standalone C++ shell include. |
| 309 | [Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | Medium | Dynamic programming | Retained rolling-state DP; removed a potentially 5,000-frame recursive secondary approach. |
| 329 | [Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) | Hard | DAG / topological BFS | Promoted iterative topological layering and removed a potentially 40,000-frame memoized DFS. |
| 338 | [Counting Bits](https://leetcode.com/problems/counting-bits/) | Easy | Bit dynamic programming | Accepted both linear recurrences; built-in population count remains forbidden. |
| 371 | [Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/) | Medium | Bit manipulation | Added the required signed 32-bit masking caveat for unbounded-integer languages. |
| 392 | [Is Subsequence](https://leetcode.com/problems/is-subsequence/) | Easy | Two pointers / indexing | Accepted two pointers and preprocessed-position follow-up. |
| 621 | [Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Medium | Greedy / heap | Accepted frequency-frame formula and heap simulation. |
| 647 | [Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) | Medium | Strings / dynamic programming | Accepted center expansion and interval DP. |
| 684 | [Redundant Connection](https://leetcode.com/problems/redundant-connection/) | Medium | Union-find / graph | Accepted union-find primary and bounded incremental path search. |
| 695 | [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Medium | Graph / grid | Restored the complete official first example; retained iterative DFS and removed recursion-risk secondary DFS. |
| 703 | [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Easy | Heap / design | Accepted bounded min-heap and verified constructor/add contracts. |
| 763 | [Partition Labels](https://leetcode.com/problems/partition-labels/) | Medium | Greedy | Accepted last-occurrence interval closure. |
| 787 | [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | Medium | Shortest paths | Accepted layered Bellman-Ford primary and stop-count state Dijkstra. |
| 876 | [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Easy | Linked list / two pointers | Accepted slow/fast pointers and count-then-advance. |
| 1143 | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Medium | Dynamic programming | Accepted full-table and space-optimized DP. |

## Generator usage and resume behavior

- Raw generations: **50/50 successful**; model attempts: **50**; model timeouts: **0**; model retries: **0**; unknown-usage attempts: **0**.
- Recorded tokens: **777,481 input**, **27,772 output**, including **611,072 cached input** and **3,752 reasoning output** tokens. Average per problem: **15,549.6 input** and **555.4 output** tokens.
- After six completed drafts, a Windows file lock interrupted replacement of the local Markdown run report while progress was being inspected. Drafts and checkpoints were intact. Resume skipped those six matching fingerprints and generated the remaining 44 without repeating a model call. This local report-write interruption is separate from Codex generation reliability.
- The preserved raw drafts have not been edited. Factual and editorial corrections were applied only to `staged_160` (and factual corrections to `facts_160`).
- Four reviewed inputs changed after generation: the Max Area example, the missing Text Justification example, and C++ includes for Copy Random List and MedianFinder. Their raw checkpoints intentionally retain the original fingerprints and will report `stale` on a future generator resume; the corrected staged records already match the corrected facts, so no regeneration is required for this pilot.

## Automated verification

- All 50 reviewed fact files load through the existing Editorial Generator input validation. Counts are 50 unique slugs, 50 unique LeetCode numbers, 10 Easy / 30 Medium / 10 Hard, with no overlap against the existing 110.
- The staged batch contains **121 examples, 158 constraint entries, 82 canonical approaches, and 40 related-problem cards**. Related cards have no self-links, duplicate category links, or title/difficulty mismatches against supported identities.
- All 50 staged files remain unapproved, match their corresponding reviewed facts for every `FACT_FIELDS` field, contain one or two approaches, and have exactly one primary approach.
- All **200 submission shells** passed available syntax/compile checks: Python `compile` 50/50, Node `--check` 50/50, Java `javac` 50/50 with platform type stubs, and WSL `g++ -std=c++17 -fsyntax-only` 50/50 with platform type stubs.
- The focused disposable database test starts from the migrated 40-problem seed, imports the 70 approved JSON records, snapshots all 110 existing problems and children, then uses temporary test-approved copies for the new 50. It verifies 50 creates, 0 updates, 0 child deletions, **160 real problems**, **640 language templates**, clean foreign keys, all four context languages for every new primary approach, unchanged original 110 snapshots, repeat import idempotency, representative APIs, and mocked Policy 9. It passed.
- Frontend: **104 tests passed**. Production build passed.
- Backend: **156 tests passed in 151.689 seconds**. Evaluation-harness tests use fake clients and test-only credentials; no real Groq request was made by the suite.
- The actual `backend/leetcoach.db` was not changed: it remains at 110 real problems plus two existing synthetic rows (112 physical rows) and 440 real plus eight synthetic templates (448 physical templates).

## Limits and next review

Template checks establish syntax and entry-point compatibility with lightweight platform type stubs; they do not execute solutions. No live Groq or Policy 9 answer was generated for these new problems, so live teaching quality and Full Solution correctness are **NOT_RUN**. Related-problem cards are editorial recommendations and may intentionally point outside the supported catalog. The records are staged, not approved or imported.

Exact review locations:

- Reviewed factual inputs: `backend/catalog/facts_160/*.json`
- Corrected unapproved records: `backend/catalog/staged_160/*.json`
- Preserved raw Codex drafts: `backend/catalog/drafts/pilot_160/*.json`
- Per-call fingerprints, usage, and attempt outcomes: `backend/catalog/drafts/pilot_160/.checkpoints/*.json`
- Generator run summary: `backend/catalog/drafts/pilot_160/report.md`
- Disposable integration regression: `backend/tests/test_catalog_pilot_160.py`
