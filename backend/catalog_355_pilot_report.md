# LeetCoach 290 → 355 Catalog Pilot Report

Date: 2026-11-27 (America/Los_Angeles)

## Outcome

The pilot produced exactly 65 new, unapproved catalog records: 13 Easy, 39 Medium, and 13 Hard. All 65 factual inputs were independently reviewed against their official public LeetCode pages, all 65 Codex editorial calls completed on the first attempt, and all staged records remain `provenance.reviewed: false` pending explicit approval.

The disposable import reached exactly 355 real problems and 1,420 real-problem language templates. A snapshot comparison proved that all existing 290 problems and their child records were unchanged. The real `backend/leetcoach.db` was not modified.

## Selection and editorial review

The batch adds 109 canonical approaches: 44 problems have two approaches and 21 have one. Primary approaches cover array/two-pointer, sliding-window, prefix-sum, stack, heap, binary-search, linked-list, tree, graph traversal, shortest path, minimum spanning tree, greedy, backtracking, dynamic-programming, divide-and-conquer, parsing, sweep-line, bit-manipulation, and stateful design patterns.

`Pass` means the generated algorithms, stated complexity, thinking steps, and recognition signals were accepted after independent review. Related cards were added to 63 problems; Hand of Straights and Zigzag Conversion remain intentionally empty because no supported-catalog recommendation was clearly useful enough to force.

| # | Problem | Difficulty | Primary pattern | Review result |
| ---: | --- | --- | --- | --- |
| 108 | `convert-sorted-array-to-binary-search-tree` | Easy | Divide and Conquer | Pass |
| 118 | `pascals-triangle` | Easy | Simulation | Pass |
| 144 | `binary-tree-preorder-traversal` | Easy | Depth-First Search | Pass |
| 160 | `intersection-of-two-linked-lists` | Easy | Pointer synchronization | Corrected the official custom-judge bounds so `skipA`/`skipB` may equal a full list length in the no-intersection case. |
| 190 | `reverse-bits` | Easy | Lookup Table / Bit Scan | Pass |
| 228 | `summary-ranges` | Easy | Array Traversal | Pass |
| 326 | `power-of-three` | Easy | Number Theory | Pass |
| 409 | `longest-palindrome` | Easy | Frequency Counting | Pass |
| 463 | `island-perimeter` | Easy | Grid Traversal | Pass |
| 605 | `can-place-flowers` | Easy | Greedy | Pass |
| 700 | `search-in-a-binary-search-tree` | Easy | BST Traversal | Pass |
| 844 | `backspace-string-compare` | Easy | Two Pointers | Pass |
| 1046 | `last-stone-weight` | Easy | Heap | Pass |
| 6 | `zigzag-conversion` | Medium | Simulation | Pass |
| 7 | `reverse-integer` | Medium | Digit Extraction | Pass; overflow requirement retained. |
| 16 | `3sum-closest` | Medium | Sorting + Two Pointers | Pass |
| 61 | `rotate-list` | Medium | Linked List Cycle and Split | Replaced generated sentence-like pattern labels with concise canonical labels; algorithm unchanged. |
| 107 | `binary-tree-level-order-traversal-ii` | Medium | Breadth-First Search | Replaced generated sentence-like pattern labels with concise BFS/DFS labels; algorithms unchanged. |
| 260 | `single-number-iii` | Medium | Bit Manipulation | Pass; mandatory linear-time/constant-space rule retained. |
| 307 | `range-sum-query-mutable` | Medium | Fenwick Tree | Pass; all constructor/update/query contracts checked. |
| 368 | `largest-divisible-subset` | Medium | Dynamic Programming | Pass |
| 376 | `wiggle-subsequence` | Medium | Greedy Dynamic Programming | Pass |
| 382 | `linked-list-random-node` | Medium | Reservoir Sampling | Pass; uniform per-node selection and follow-up retained. |
| 442 | `find-all-duplicates-in-an-array` | Medium | Index Mapping | Pass; mandatory O(n)/constant-auxiliary-space rule retained. |
| 451 | `sort-characters-by-frequency` | Medium | Bucket Sort | Pass |
| 456 | `132-pattern` | Medium | Monotonic Stack | Pass |
| 516 | `longest-palindromic-subsequence` | Medium | Interval Dynamic Programming | Replaced two generated sentence-like pattern labels; algorithms unchanged. |
| 523 | `continuous-subarray-sum` | Medium | Prefix Remainders | Pass |
| 528 | `random-pick-with-weight` | Medium | Prefix Sums + Binary Search | Pass; constructor and randomized method contract checked. |
| 540 | `single-element-in-a-sorted-array` | Medium | Binary Search | Pass; mandatory O(log n)/O(1) rule retained. |
| 542 | `01-matrix` | Medium | Multi-Source BFS | Pass |
| 547 | `number-of-provinces` | Medium | Connected Components | Pass |
| 581 | `shortest-unsorted-continuous-subarray` | Medium | Greedy Boundary Detection | Pass |
| 611 | `valid-triangle-number` | Medium | Sorting + Two Pointers | Pass |
| 622 | `design-circular-queue` | Medium | Circular Array | Pass; all seven public methods checked and built-in-queue prohibition retained. |
| 662 | `maximum-width-of-binary-tree` | Medium | Indexed BFS | Pass; index rebasing addresses language overflow risk. |
| 670 | `maximum-swap` | Medium | Greedy | Pass |
| 678 | `valid-parenthesis-string` | Medium | Greedy Range | Pass |
| 698 | `partition-to-k-equal-sum-subsets` | Medium | Bitmask Dynamic Programming | Replaced two generated sentence-like pattern labels; algorithms unchanged. |
| 729 | `my-calendar-i` | Medium | Ordered Intervals | Pass; half-open interval semantics retained. |
| 740 | `delete-and-earn` | Medium | Dynamic Programming | Pass |
| 767 | `reorganize-string` | Medium | Greedy | Pass |
| 785 | `is-graph-bipartite` | Medium | Graph Coloring | Pass; disconnected components handled. |
| 797 | `all-paths-from-source-to-target` | Medium | Backtracking | Pass |
| 846 | `hand-of-straights` | Medium | Sorted Frequency Greedy | Pass |
| 881 | `boats-to-save-people` | Medium | Sorting + Two Pointers | Promoted the standard sorted two-pointer approach over the valid counting alternative. |
| 901 | `online-stock-span` | Medium | Monotonic Stack | Pass; amortized bound checked. |
| 934 | `shortest-bridge` | Medium | Mark + Multi-Source BFS | Pass |
| 946 | `validate-stack-sequences` | Medium | Stack Simulation | Pass |
| 986 | `interval-list-intersections` | Medium | Two Pointers | Pass |
| 1091 | `shortest-path-in-binary-matrix` | Medium | Breadth-First Search | Pass; eight-direction movement and path-length definition retained. |
| 1584 | `min-cost-to-connect-all-points` | Medium | Minimum Spanning Tree | Pass; dense Prim is primary for n ≤ 1000. |
| 30 | `substring-with-concatenation-of-all-words` | Hard | Aligned Sliding Window | Pass; duplicate-word multiplicity retained. |
| 52 | `n-queens-ii` | Hard | Bitmask Backtracking | Pass |
| 65 | `valid-number` | Hard | Parsing | Pass; decimal/exponent grammar checked. |
| 123 | `best-time-to-buy-and-sell-stock-iii` | Hard | Dynamic Programming | Pass |
| 140 | `word-break-ii` | Hard | Feasibility DP + DFS | Pass; answer-size constraint and word reuse retained. |
| 154 | `find-minimum-in-rotated-sorted-array-ii` | Hard | Duplicate-Aware Binary Search | Pass; documented O(n) duplicate worst case. |
| 188 | `best-time-to-buy-and-sell-stock-iv` | Hard | Compressed Transaction DP | Pass |
| 214 | `shortest-palindrome` | Hard | Prefix Function | Pass |
| 218 | `the-skyline-problem` | Hard | Sweep Line | Pass; key-point merging and terminal height zero retained. |
| 273 | `integer-to-english-words` | Hard | Three-Digit Decomposition | Pass |
| 282 | `expression-add-operators` | Hard | Backtracking | Pass; precedence and leading-zero rules retained. |
| 327 | `count-of-range-sum` | Hard | Merge-Sort Counting | Pass; wide prefix sums called out. |
| 493 | `reverse-pairs` | Hard | Merge-Sort Counting | Pass; doubled-value overflow called out. |

## Factual inputs and provenance

- Each problem was reviewed individually against `https://leetcode.com/problems/{slug}/` on 2026-11-27.
- The factual files preserve the official identity, difficulty, all visible examples, constraints, task rules, mandatory complexity clauses, optional follow-ups, and reconstructed four-language entry points.
- Descriptions and task summaries are original restatements. No execution time or memory limit was invented, no solution text was copied, and no redistribution permission is claimed.
- Facts are marked reviewed because they are the controlled generator inputs. Generated/staged editorial remains unapproved.

One factual transcription was corrected during review: Intersection of Two Linked Lists now permits `skipA == listA length` and `skipB == listB length`, which is necessary for the no-intersection custom-judge case. The corrected facts and staged record match; the historical raw draft is intentionally preserved.

## Generator run and token usage

- Model: `gpt-5.6-sol`
- Reasoning effort: `medium`
- Authentication: local ChatGPT-authenticated Codex CLI
- Provider calls: 65
- First-pass generated: 65/65
- Failures: 0
- Retries: 0
- Timeouts: 0
- Stale/resumed skips: 0
- Checkpoints with recorded usage: 65/65
- Observed checkpoint span: 14 minutes 37 seconds
- Total input tokens: 1,044,419 (average 16,068/problem)
- Cached input tokens: 871,296 (average 13,405/problem)
- Output tokens: 35,904 (average 552/problem)
- Reasoning output tokens: 6,287 (average 97/problem)

Exact per-call input/output/cached/reasoning usage is retained in each checkpoint and summarized in the generator report. No Groq or standalone OpenAI API calls were made.

## Automated verification

| Check | Result |
| --- | --- |
| Facts/drafts/staged file counts | PASS — 65 / 65 / 65 |
| Difficulty distribution | PASS — 13 Easy / 39 Medium / 13 Hard |
| Existing-catalog slug overlap | PASS — none |
| Importer/editorial schema validation | PASS — 65/65 |
| Staged provenance | PASS — 65/65 remain `reviewed: false` |
| Exactly one primary approach | PASS — 65/65 |
| Python submission-shell parse | PASS — 65/65 |
| JavaScript `node --check` | PASS — 65/65 |
| Java `javac` compile with judge type stubs | PASS — 65/65 |
| C++17 WSL `g++ -fsyntax-only` with judge type stubs | PASS — 65/65 |
| Disposable migrated database | PASS — 355 real problems / 1,420 templates |
| Existing 290 snapshot | PASS — IDs and all snapshotted child content unchanged |
| Main FastAPI SQLite database | PASS — unchanged SHA-256 `BC80FE4F867BE38CFFA83B32B628C56423B7CF58A9F729C9B050F1B9C41284C9`; still 292 physical rows and 1,168 templates (including the two local synthetic rows) |
| Import plan | PASS — 65 creates / 0 updates / 0 deletions |
| Repeat import | PASS — 65 unchanged |
| SQLite foreign keys | PASS — no violations |
| Four-language context lookup | PASS — all 260 new contexts |
| Representative problem/related APIs | PASS |
| Mocked Policy 9 linked-guidance request | PASS — policy 9, no live provider |
| Backend suite | PASS — 159 tests |
| Frontend suite | PASS — 104 tests |
| Frontend production build | PASS |

## Paths and review gate

- Reviewed factual inputs: `backend/catalog/facts_355/`
- Unapproved corrected staged records: `backend/catalog/staged_355/`
- Preserved raw drafts: `backend/catalog/drafts/pilot_355/*.json`
- Per-call usage/fingerprint checkpoints: `backend/catalog/drafts/pilot_355/.checkpoints/`
- Generator summary: `backend/catalog/drafts/pilot_355/report.md`
- This report: `backend/catalog_355_pilot_report.md`

The 65 staged records have not been copied into `backend/catalog/problems/`, imported into the main SQLite database, approved, committed, or pushed.

## Remaining limitations

- Submission templates were syntax/compile checked as entry-point shells; they do not contain algorithms and were not executed against examples.
- Editorial review validates the described algorithms and complexity claims, not future Policy 9 generated Full Solutions. No live Full Solution correctness is implied.
- Randomized/custom-judge behavior for Linked List Random Node, Random Pick with Weight, Range Sum Query - Mutable, Design Circular Queue, My Calendar I, and Online Stock Span was reviewed at the interface/invariant level, not executed as a solution.
- TreeNode and ListNode are supplied by LeetCode; local compile checks used minimal type stubs only.
- Hand of Straights and Zigzag Conversion intentionally have no related card rather than a weak recommendation.

There are no substantive blockers for an explicit approval/finalization phase.
