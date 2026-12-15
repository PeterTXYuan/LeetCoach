# 875→940 independent Sol review ledger

The current GPT-6 Sol session reviewed all 65 Luna drafts and 68 original approaches against factual inputs, maximum constraints, generated explanations, four-language contracts, and related cards. Corrections are limited to staged editorial copies, apart from three verified task-fact omissions. Original Luna assembled drafts and generation checkpoints remain untouched in the ignored pilot directory. One invalid FoodRatings approach was removed, leaving 67 independently approved approaches. Staged records remain `provenance.reviewed: false` until promotion.

## First-pass outcome

**45/65 (69.2%)** passed without correction; **14** needed substantive algorithm, factual, complexity, or implementation-feasibility corrections; **6** needed minor teaching or related-card changes. All 65 have explicit final editorial approval in the table below.

| Difficulty | First pass | Total | First-pass rate | Substantive corrections | Minor-only corrections |
| --- | ---: | ---: | ---: | ---: | ---: |
| Easy | 16 | 21 | 76.2% | 2 | 3 |
| Medium | 19 | 28 | 67.9% | 6 | 3 |
| Hard | 10 | 16 | 62.5% | 6 | 0 |

## Per-problem decisions

| # | Problem | Difficulty | Reviewed canonical approach IDs | First-pass issue | Severity | Correction | Final |
| ---: | --- | --- | --- | --- | --- | --- | --- |
| 2652 | `sum-multiples` | Easy | `check-each-number` | Approved first pass | None | None | Approved |
| 3316 | `find-maximum-removals-from-source-string` | Medium | `subsequence-dp-minimum-kept` | Binary search wrongly treated arbitrary removable indices as a mandatory prefix. | Substantive | Replaced with minimum-kept subsequence DP; checked 300 random small cases against exhaustive deletion subsets. | Approved |
| 2848 | `points-that-intersect-with-cars` | Easy | `mark-covered-coordinates` | Approved first pass | None | None | Approved |
| 3351 | `sum-of-good-subsequences` | Hard | `dynamic-programming-by-ending-value` | Approved first pass | None | None | Approved |
| 2586 | `count-the-number-of-vowel-strings-in-range` | Easy | `scan-range` | Approved first pass | None | None | Approved |
| 2338 | `count-the-number-of-ideal-arrays` | Hard | `prime-exponents-and-stars-bars` | Stars-and-bars explanation omitted the initial value's prime exponents. | Substantive | Counted n nonnegative exponent slots, including the initial value; checked 28 small cases against enumeration. | Approved |
| 3405 | `count-the-number-of-arrays-with-k-matching-adjacent-elements` | Hard | `choose-equal-boundaries` | Approved first pass | None | None | Approved |
| 667 | `beautiful-arrangement-ii` | Medium | `bounded-zigzag` | Approved first pass | None | None | Approved |
| 2233 | `maximum-product-after-k-increments` | Medium | `raise-smallest-first` | Approved first pass | None | None | Approved |
| 1288 | `remove-covered-intervals` | Medium | `sort-and-scan` | Approved first pass | None | None | Approved |
| 2719 | `count-of-integers` | Hard | `digit-dp-prefix-count` | The 22-digit lower bound cannot safely be decremented using a fixed-width integer. | Substantive | Specified decimal-string decrement for the lower prefix count. | Approved |
| 2592 | `maximize-greatness-of-an-array` | Medium | `sorted-greedy-matching` | Approved first pass | None | None | Approved |
| 777 | `swap-adjacent-in-lr-string` | Medium | `two-pointer-invariant` | Approved first pass | None | None | Approved |
| 513 | `find-bottom-left-tree-value` | Medium | `level-order-traversal, left-first-depth-first-search` | Recursive alternative can exceed Python's call-depth limit on a 10,000-node skewed tree. | Substantive | Made left-first DFS iterative with explicit node-depth stack. | Approved |
| 1896 | `minimum-cost-to-change-the-final-value-of-expression` | Hard | `stacked-value-costs` | Approved first pass | None | None | Approved |
| 2942 | `find-words-containing-character` | Easy | `scan-each-word` | Approved first pass | None | None | Approved |
| 2876 | `count-visited-nodes-in-a-directed-graph` | Hard | `peel-and-propagate` | Peeling-order step propagated counts before successors were known. | Substantive | Specified reverse peeled order after cycle counts are assigned. | Approved |
| 2545 | `sort-the-students-by-their-kth-score` | Medium | `sort-by-kth-score` | Generated description still said 2^50 rows/columns after the Phase 1 fact correction; matrix-diagonal card was weak. | Substantive | Corrected description to 250 and removed the unrelated card. | Approved |
| 3386 | `button-with-longest-push-time` | Easy | `single-pass-duration-scan` | Approved first pass | None | None | Approved |
| 504 | `base-7` | Easy | `repeated-division` | Approved first pass | None | None | Approved |
| 1275 | `find-winner-on-a-tic-tac-toe-game` | Easy | `replay-and-check-wins` | Approved first pass | None | None | Approved |
| 1496 | `path-crossing` | Easy | `track-visited-positions` | Approved first pass | None | None | Approved |
| 834 | `sum-of-distances-in-tree` | Hard | `rerooted-tree-dp` | Approved first pass | None | None | Approved |
| 3190 | `find-minimum-operations-to-make-all-elements-divisible-by-three` | Easy | `count-nonmultiples` | Approved first pass | None | None | Approved |
| 2615 | `sum-of-distances` | Medium | `grouped-indices-running-sums` | Subarray Sum Equals K card shared only generic prefix-processing vocabulary. | Minor | Removed the weak related card. | Approved |
| 1738 | `find-kth-largest-xor-coordinate-value` | Medium | `prefix-xor-min-heap` | Full prefix table used avoidable memory on a million-cell input. | Minor | Explained rolling-row prefix XOR with O(n+k) extra space. | Approved |
| 2457 | `minimum-addition-to-make-integer-beautiful` | Medium | `round-up-by-place` | Approved first pass | None | None | Approved |
| 2428 | `maximum-sum-of-an-hourglass` | Medium | `scan-every-window` | Approved first pass | None | None | Approved |
| 2493 | `divide-nodes-into-the-maximum-number-of-groups` | Hard | `bipartite-check-and-component-diameters` | Approved first pass | None | None | Approved |
| 2605 | `form-smallest-number-from-two-digit-arrays` | Easy | `check-digit-pairs` | Approved first pass | None | None | Approved |
| 1694 | `reformat-phone-number` | Easy | `greedy-left-to-right` | Approved first pass | None | None | Approved |
| 766 | `toeplitz-matrix` | Easy | `compare-diagonal-neighbors` | Transpose Matrix card did not teach diagonal equality. | Minor | Removed the weak related card. | Approved |
| 664 | `strange-printer` | Hard | `interval-dynamic-programming` | Approved first pass | None | None | Approved |
| 2151 | `maximum-good-people-based-on-statements` | Hard | `enumerate-assignments` | Approved first pass | None | None | Approved |
| 1130 | `minimum-cost-tree-from-leaf-values` | Medium | `monotonic-stack, interval-dynamic-programming` | Approved first pass | None | None | Approved |
| 2679 | `sum-in-a-matrix` | Medium | `sort-rows` | Approved first pass | None | None | Approved |
| 2331 | `evaluate-boolean-binary-tree` | Easy | `recursive-evaluation` | Symmetric Tree card shared only a tree traversal shape. | Minor | Removed the weak related card. | Approved |
| 1016 | `binary-string-with-substrings-representing-1-to-n` | Medium | `enumerate-binary-substrings` | Approved first pass | None | None | Approved |
| 725 | `split-linked-list-in-parts` | Medium | `count-and-cut` | Approved first pass | None | None | Approved |
| 2353 | `design-a-food-rating-system` | Medium | `lazy-max-heaps` | Primary ordered-set design was not available as a practical built-in in Python and JavaScript. | Substantive | Removed that approach and promoted the portable lazy-heap approach; removed weak class-state card. | Approved |
| 1043 | `partition-array-for-maximum-sum` | Medium | `prefix-dynamic-programming` | Fact and description omitted the official 32-bit-answer guarantee outside the Constraints list. | Substantive | Added the verified guarantee to facts and staged description; preserved Luna draft/checkpoint. | Approved |
| 3192 | `minimum-operations-to-make-binary-array-elements-equal-to-one-ii` | Medium | `track-flip-parity` | Approved first pass | None | None | Approved |
| 566 | `reshape-the-matrix` | Easy | `linear-index-mapping` | Approved first pass | None | None | Approved |
| 459 | `repeated-substring-pattern` | Easy | `prefix-function` | Approved first pass | None | None | Approved |
| 1878 | `get-biggest-three-rhombus-sums-in-a-grid` | Medium | `diagonal-prefix-sums` | Approved first pass | None | None | Approved |
| 2815 | `max-pair-sum-in-an-array` | Easy | `group-by-largest-digit` | Approved first pass | None | None | Approved |
| 2261 | `k-divisible-elements-subarrays` | Medium | `prefix-trie` | Approved first pass | None | None | Approved |
| 1003 | `check-if-word-is-valid-after-substitutions` | Medium | `stack-reduce` | Approved first pass | None | None | Approved |
| 3295 | `report-spam-message` | Medium | `hash-set-membership` | Top K Frequent Words card taught frequency ranking rather than exact banned-word matches. | Minor | Removed the weak related card. | Approved |
| 1728 | `cat-and-mouse-ii` | Hard | `retrograde-game-analysis` | Depth-1000 memoized minimax could exceed Python's call limit and create millions of states. | Substantive | Replaced it with iterative reverse game-state reachability, forced-win distance, terminal priorities, and timeout handling. | Approved |
| 843 | `guess-the-word` | Hard | `minimax-feedback-elimination` | Interactive guidance omitted the strict call cap, and facts omitted the official reasonable-strategy judge condition. | Substantive | Capped calls at allowedGuesses, stopped on six matches, stated the heuristic's guarantee limit, and added the verified judge condition to facts and staged description. | Approved |
| 1659 | `maximize-grid-happiness` | Hard | `row-profile-dp` | Approved first pass | None | None | Approved |
| 2513 | `minimize-the-maximum-of-two-arrays` | Medium | `binary-search-counts` | The combined eligibility count used the intersection formula instead of the union. | Substantive | Used x-floor(x/lcm) for the combined pool, wide arithmetic, and checked 864 small counts. | Approved |
| 1541 | `minimum-insertions-to-balance-a-parentheses-string` | Medium | `greedy-track-required-closers` | Approved first pass | None | None | Approved |
| 1702 | `maximum-binary-string-after-change` | Medium | `single-zero-position` | Approved first pass | None | None | Approved |
| 2996 | `smallest-missing-integer-greater-than-sequential-prefix-sum` | Easy | `prefix-sum-set-scan` | Approved first pass | None | None | Approved |
| 1455 | `check-if-a-word-occurs-as-a-prefix-of-any-word-in-a-sentence` | Easy | `scan-words` | Approved first pass | None | None | Approved |
| 2056 | `number-of-valid-move-combinations-on-chessboard` | Hard | `enumerate-and-check-trajectories` | Approved first pass | None | None | Approved |
| 2203 | `minimum-weighted-subgraph-with-the-required-paths` | Hard | `dijkstra-common-merge` | Approved first pass | None | None | Approved |
| 3007 | `maximum-number-that-sum-of-the-prices-is-less-than-or-equal-to-k` | Medium | `binary-search-bit-counts` | Approved first pass | None | None | Approved |
| 2609 | `find-the-longest-balanced-substring-of-a-binary-string` | Easy | `adjacent-run-scan` | Longest Valid Parentheses card used a different balancing rule. | Minor | Removed the weak related card. | Approved |
| 2525 | `categorize-box-according-to-criteria` | Easy | `direct-threshold-checks` | Three dimensions can multiply to 10^15, overflowing 32-bit intermediate arithmetic. | Substantive | Specified wide volume multiplication in Java and C++. | Approved |
| 3392 | `count-subarrays-of-length-three-with-a-condition` | Easy | `scan-length-three-windows` | Comparing against half the middle element risks integer truncation, especially for negative odd values. | Substantive | Specified integer comparison 2*(first+third)==middle. | Approved |
| 2266 | `count-number-of-texts` | Medium | `rolling-dynamic-programming` | Approved first pass | None | None | Approved |
| 828 | `count-unique-characters-of-all-substrings-of-a-given-string` | Hard | `occurrence-contributions` | Fact and description omitted the official 32-bit-answer guarantee outside the Constraints list. | Substantive | Added the verified guarantee to facts and staged description; preserved Luna draft/checkpoint. | Approved |

## Review evidence and limits

- Three focused comparisons passed: Maximum Removals DP against exhaustive subsets (300 random cases), Ideal Arrays' stars-and-bars formula against enumeration (28 cases), and combined eligibility for two arrays against brute counts (864 cases). These validate specific corrected invariants, not executable Full Solutions for all 65 problems.
- Related cards were checked against the approved catalog's slug/title/difficulty metadata. Six weak cards were removed; remaining empty groups are intentional. External cards, if any, open the official problem URL without claiming Coach coverage.
- Cross-language class/function names, parameters, return shapes, TreeNode/ListNode/Master types, and numeric bounds were compared with factual interfaces and existing catalog conventions. All 260 submission shells parse or compile, but byte-for-byte parity with every current interactive LeetCode editor snippet remains unverified. No confirmed substantive interface mismatch remains.
- Cat and Mouse II now describes an iterative finite game-state analysis rather than a recursion-heavy 1000-turn search. The forced-win distance and terminal-priority explanation received particular scrutiny; no runtime solution was generated or executed. Guess the Word uses a practical minimax heuristic; arbitrary candidate lists do not have a universal proof of success within the minimum allowed guesses, so this remains an explicit limitation of that interactive problem.
- Verified official task statements outside the Constraints section added the 32-bit-answer guarantees for Partition Array for Maximum Sum and Count Unique Characters, plus the reasonable-strategy judge condition for Guess the Word. The previous factual inputs are archived under `backend/catalog/drafts/pilot_940/.before_phase2_fact_amendments/`; `phase2_fact_amendments.json` records the additions. Historical draft fingerprints now describe their original, pre-amendment facts and were deliberately not rewritten or regenerated. Staged factual fields match the corrected facts.
- Originality spot-checking found no near-verbatim descriptions against the candidate-source text (highest normalized sequence similarity 0.50); this heuristic is not a legal originality guarantee. Source permissions still claim no LeetCode prose redistribution license.
- Independent review was performed in this parent Sol session; session token accounting is not exposed, so review/correction tokens cannot be reported. Generation token usage remains in the original checkpoints and pilot report. No extra model calls were made for benchmarking or editorial regeneration.
