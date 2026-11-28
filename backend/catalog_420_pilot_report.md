# LeetCoach 355 → 420 Catalog Pilot Report

Date: 2026-11-28 (America/Los_Angeles)

## Outcome

The pilot produced exactly 65 new unapproved catalog records: 13 Easy, 39 Medium, and 13 Hard. The batch contains 108 canonical approaches (43 problems have two approaches and 22 have one), exactly one primary approach per problem, and one manually reviewed related-problem card per problem. All staged records remain `provenance.reviewed: false` pending explicit approval.

The disposable import reached exactly 420 real problems and 1,680 real-problem language templates. A full snapshot comparison proved that the existing 355 problems and their child records were unchanged. The actual `backend/leetcoach.db` was not modified.

## Factual review and provenance

Each problem was individually checked against its official public LeetCode page on 2026-11-28. Because `leetcode.com` returned a Cloudflare challenge to the required terminal-only client, the factual review used LeetCode's official public `leetcode.cn` page for the same slug; the canonical `https://leetcode.com/problems/{slug}/` URL remains recorded by the existing schema. No authenticated endpoint, GraphQL collection, or automated statement import was used.

The facts preserve the official identity, difficulty, visible examples, constraints, task rules outside the constraint block, mandatory complexity/in-place clauses, optional follow-ups, and reconstructed Python, Java, JavaScript, and C++ entry points. Task descriptions and explanations are original restatements. No runtime or memory limit was invented, no solution text was copied, and no redistribution license is claimed.

One factual correction was made after generation: the full official numeric bounds for Sliding Window Median (`1 <= k <= nums.length <= 10^5` and signed 32-bit `nums[i]`) were restored in both facts and staged data. Its historical raw draft and original checkpoint were intentionally preserved, so that one checkpoint now has a stale pre-correction input fingerprint; no regeneration was needed because the editorial algorithm was unaffected.

## Selection and independent editorial review

All 65 generated records were reviewed for algorithm validity, realistic time/space complexity, worst-case constraints, recursion depth, integer overflow, language-specific concerns, teaching steps, recognition signals, and related cards. The selected primary approaches cover traversal, BFS/DFS, tree DP, greedy, stacks, heaps, tries, union-find, binary search on answer, monotonic deque, backtracking, bitmask DP, parsing, geometry, and stateful design.

| # | Problem | Difficulty | Primary approach | Review result |
| ---: | --- | --- | --- | --- |
| 94 | `binary-tree-inorder-traversal` | Easy | Iterative Stack | Pass |
| 122 | `best-time-to-buy-and-sell-stock-ii` | Medium | Greedy Positive Differences | Pass |
| 222 | `count-complete-tree-nodes` | Medium | Binary Search the Last Level | Pass |
| 232 | `implement-queue-using-stacks` | Easy | Two Stacks with Lazy Transfer | Pass |
| 404 | `sum-of-left-leaves` | Easy | Depth-First Search | Pass |
| 427 | `construct-quad-tree` | Medium | Prefix Sum and Recursive Subdivision | Pass |
| 433 | `minimum-genetic-mutation` | Medium | Breadth-First Search | Pass |
| 436 | `find-right-interval` | Medium | Sorted Starts with Binary Search | Pass |
| 441 | `arranging-coins` | Easy | Quadratic Formula | Pass |
| 443 | `string-compression` | Medium | Two-Pointer Run Scan | Pass; mandatory in-place/O(1) rule retained |
| 445 | `add-two-numbers-ii` | Medium | Digit Stacks | Pass; no-reversal follow-up retained |
| 460 | `lfu-cache` | Hard | Frequency Buckets with LRU Order | Pass; average-O(1) requirement retained |
| 472 | `concatenated-words` | Hard | Length-Ordered Trie with DP | Pass |
| 473 | `matchsticks-to-square` | Medium | Descending Backtracking | Pass |
| 474 | `ones-and-zeroes` | Medium | Two-Dimensional 0/1 Knapsack | Pass |
| 480 | `sliding-window-median` | Hard | Two Heaps with Lazy Deletion | Pass; complete numeric bounds restored |
| 498 | `diagonal-traverse` | Medium | Direction and Boundary Simulation | Pass |
| 502 | `ipo` | Hard | Sorted Projects with a Max-Heap | Pass; signed-32-bit answer rule retained |
| 515 | `find-largest-value-in-each-tree-row` | Medium | Level-Order Traversal | Pass |
| 529 | `minesweeper` | Medium | Breadth-First Reveal | Pass; eight-neighbor reveal semantics retained |
| 535 | `encode-and-decode-tinyurl` | Medium | Sequential ID Map | Pass; stateful codec contract checked |
| 557 | `reverse-words-in-a-string-iii` | Easy | Scan and Reverse Each Word | Pass |
| 589 | `n-ary-tree-preorder-traversal` | Easy | Iterative Stack | Pass; avoids the height-1000 recursion risk |
| 593 | `valid-square` | Medium | Pairwise Squared Distances | Pass; nonzero side check retained |
| 617 | `merge-two-binary-trees` | Easy | Recursive Depth-First Merge | Pass |
| 623 | `add-one-row-to-tree` | Medium | Level-Order BFS | Pass; iterative primary avoids depth-10,000 recursion |
| 636 | `exclusive-time-of-functions` | Medium | Call Stack with Previous Time | Pass; inclusive end timestamps retained |
| 637 | `average-of-levels-in-binary-tree` | Easy | Level-Order BFS | Pass; wide sums required by value bounds |
| 641 | `design-circular-deque` | Medium | Circular Array | Pass; all nine public methods checked |
| 648 | `replace-words` | Medium | Prefix Trie | Pass |
| 653 | `two-sum-iv-input-is-a-bst` | Easy | DFS with Seen Values | Pass; distinct-node rule retained |
| 679 | `24-game` | Hard | Pairwise Value Backtracking | Pass; real division and no unary/concatenation rules retained |
| 680 | `valid-palindrome-ii` | Easy | Two Pointers with One Deletion | Pass |
| 685 | `redundant-connection-ii` | Hard | Two-Parent Check and Union-Find | Pass; last-input tie rule retained |
| 692 | `top-k-frequent-words` | Medium | Frequency Map and Bounded Heap | Pass; lexicographic tie order retained |
| 701 | `insert-into-a-binary-search-tree` | Medium | Iterative BST Descent | Pass |
| 705 | `design-hashset` | Easy | Direct Address Table | Pass; built-in hash table prohibition retained |
| 706 | `design-hashmap` | Easy | Direct-Address Table | Pass; built-in hash table prohibition retained |
| 719 | `find-k-th-smallest-pair-distance` | Hard | Binary Search on Distance | Pass |
| 726 | `number-of-atoms` | Hard | Recursive Descent Counting | Pass; nested multipliers and output ordering retained |
| 769 | `max-chunks-to-make-sorted` | Medium | Prefix Maximum Boundaries | Pass; permutation-specific invariant is explicit |
| 779 | `k-th-symbol-in-grammar` | Medium | Parity of Set Bits | Pass |
| 802 | `find-eventual-safe-states` | Medium | Reverse Topological Elimination | Pass; self-loop/cycle semantics retained |
| 807 | `max-increase-to-keep-city-skyline` | Medium | Row and Column Maxima | Pass |
| 815 | `bus-routes` | Hard | Stop-Indexed BFS | Pass; level counts buses rather than stops |
| 820 | `short-encoding-of-words` | Medium | Reverse Trie Leaves | Pass |
| 827 | `making-a-large-island` | Hard | Component Labeling | Pass; duplicate neighboring components are deduplicated |
| 841 | `keys-and-rooms` | Medium | Iterative Graph Traversal | Pass |
| 862 | `shortest-subarray-with-sum-at-least-k` | Hard | Prefix Sums with Monotonic Deque | Pass; signed prefix sums required |
| 886 | `possible-bipartition` | Medium | BFS Two-Coloring | Pass; disconnected components handled |
| 890 | `find-and-replace-pattern` | Medium | Bidirectional Mapping | Pass after one schema-validation retry |
| 909 | `snakes-and-ladders` | Medium | Breadth-First Search | Pass; exactly one jump per die roll retained |
| 912 | `sort-an-array` | Medium | In-Place Heap Sort | Pass; O(n log n), no built-in sort, O(1) auxiliary space |
| 916 | `word-subsets` | Medium | Maximum Letter Requirements | Pass |
| 931 | `minimum-falling-path-sum` | Medium | Bottom-Up Dynamic Programming | Pass |
| 968 | `binary-tree-cameras` | Hard | Postorder Greedy | Pass; root coverage case retained |
| 973 | `k-closest-points-to-origin` | Medium | Quickselect by Squared Distance | Pass; squared values remain safe in the target languages |
| 980 | `unique-paths-iii` | Hard | Backtracking with Remaining-Cell Count | Pass; every non-obstacle cell is visited exactly once |
| 983 | `minimum-cost-for-tickets` | Medium | Bottom-Up Travel-Day DP | Pass; pass coverage endpoints checked |
| 1029 | `two-city-scheduling` | Medium | Greedy by Cost Difference | Pass; exact half-per-city quota retained |
| 1207 | `unique-number-of-occurrences` | Easy | Frequency Map and Set | Pass |
| 1466 | `reorder-routes-to-make-all-paths-lead-to-the-city-zero` | Medium | Rooted Tree Traversal | Pass |
| 1482 | `minimum-number-of-days-to-make-m-bouquets` | Medium | Binary Search on Day | Pass; disjoint adjacent flowers and overflow-safe feasibility checked |
| 1679 | `max-number-of-k-sum-pairs` | Medium | Complement Frequency Map | Pass |
| 1926 | `nearest-exit-from-entrance-in-maze` | Medium | Breadth-First Search | Pass; entrance is explicitly excluded as an exit |

No generated algorithm or complexity claim required a substantive rewrite. Review added 65 manually chosen related cards to staged records. Raw model drafts remain unchanged.

## Generator run and usage

- Model: `gpt-5.6-sol`
- Reasoning effort: `medium`
- Authentication: local ChatGPT-authenticated Codex CLI
- Provider calls: 66 total for 65 problems
- First-pass generated: 64/65
- First-pass failure: 1 (`find-and-replace-pattern` returned an empty required approach field)
- Resume result: 64 fingerprint-matched skips, one successful retry
- Retries: 1
- Timeouts: 0
- Attempts with unknown token usage: 0
- Checkpoints with recorded usage: 65/65 problems, 66/66 attempts
- Observed checkpoint span: about 15.2 minutes
- Total input tokens: 1,061,699 (about 16,334 per problem including the retry)
- Cached input tokens: 868,864 (about 13,367 per problem)
- Output tokens: 36,659 (about 564 per problem)
- Reasoning output tokens: 6,360 (about 98 per problem)

`find-and-replace-pattern` accounts for two attempts: 32,212 input, 29,696 cached input, 1,278 output, and 206 reasoning-output tokens. Exact per-attempt usage, status, and fingerprints are retained in `backend/catalog/drafts/pilot_420/.checkpoints/`; cumulative per-problem input/output totals are also listed in `backend/catalog/drafts/pilot_420/report.md`.

No Groq or standalone OpenAI API call was made.

## Automated verification

| Check | Result |
| --- | --- |
| Facts / raw drafts / staged records | PASS — 65 / 65 / 65 |
| Difficulty distribution | PASS — 13 Easy / 39 Medium / 13 Hard |
| Existing-catalog overlap | PASS — none |
| Generator/editorial schema validation | PASS — 65/65 |
| Factual parity (`FACT_FIELDS`) | PASS — 65/65 |
| Staged provenance | PASS — all 65 remain `reviewed: false` |
| Canonical approaches | PASS — 108 total; exactly one primary per problem |
| Related metadata | PASS — one reviewed supported-catalog card per problem |
| Python submission-shell parse | PASS — 65/65 |
| JavaScript `node --check` | PASS — 65/65 |
| Java `javac` with judge type stubs | PASS — 65/65 |
| C++17 WSL `g++ -fsyntax-only` with judge type stubs | PASS — 65/65 |
| Disposable migrated database | PASS — 420 real problems / 1,680 templates |
| Existing 355 snapshot | PASS — IDs and all snapshotted child content unchanged |
| Import plan | PASS — 65 creates / 0 updates / 0 deletions |
| Repeat import | PASS — 65 unchanged |
| SQLite foreign keys | PASS — no violations |
| Four-language context lookup | PASS — all 260 new contexts |
| Representative problem and related APIs | PASS |
| Mocked Policy 9 linked-guidance request | PASS — policy 9, no live provider |
| Backend suite | PASS — 160 tests in 178.777 seconds |
| Frontend suite | PASS — 104 tests |
| Frontend production build | PASS |
| Main FastAPI database | PASS — unchanged SHA-256 `A723093D90EF3A055051F604C8BE2A554B0372329F53891667CEC473F6632DCF`; still 357 physical problem rows and 1,428 templates (355 real plus two local synthetic rows and their eight templates) |

## Paths and review gate

- Reviewed factual inputs: `backend/catalog/facts_420/`
- Unapproved corrected staged records: `backend/catalog/staged_420/`
- Preserved raw drafts: `backend/catalog/drafts/pilot_420/*.json`
- Usage/fingerprint checkpoints: `backend/catalog/drafts/pilot_420/.checkpoints/`
- Generator summary: `backend/catalog/drafts/pilot_420/report.md`
- Disposable verification test: `backend/tests/test_catalog_pilot_420.py`
- This report: `backend/catalog_420_pilot_report.md`

The 65 staged records were not copied into `backend/catalog/problems/`, imported into the main database, approved, committed, or pushed.

## Remaining limitations

- Submission templates are entry-point shells. They were parsed/compiled with minimal judge type stubs, not executed as problem solutions.
- Editorial review validates the described approaches and complexity claims; it does not validate future Policy 9 generated Full Solutions. No live Full Solution correctness is implied.
- Custom-judge behavior for LFU Cache, HashSet, HashMap, queue/deque, and TinyURL was reviewed at the interface/invariant level, not through completed solution execution.
- `sliding-window-median` has one intentionally stale historical raw checkpoint because its factual constraints were corrected after generation; the staged record matches the corrected facts.
- The official LeetCode China mirror was used for terminal-only source review because the canonical US pages returned Cloudflare challenges. Canonical US problem URLs remain recorded.

There are no substantive blockers for an explicit approval/finalization phase.
