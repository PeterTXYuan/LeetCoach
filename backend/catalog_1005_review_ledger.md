# 940→1005 independent Sol editorial review ledger

All 65 Luna/High drafts and all 71 proposed approaches were independently reviewed against the factual inputs, maximum constraints, generated descriptions, thinking steps, recognition signals, four-language interfaces, and related cards. Corrections are confined to staged editorial copies except two verified factual omissions. The 65 original assembled drafts and checkpoints remain untouched. The uncommitted quadratic linked-list alternative was removed, leaving 70 proposed canonical approaches. Staged records remain `provenance.reviewed: false` until promotion.

## First-pass outcome

**46/65 (70.8%)** passed without changes; **14** needed substantive algorithmic, factual, complexity, or implementation-feasibility corrections; **5** needed only related-card changes. Every row below has an explicit final review decision.

| Difficulty | First pass | Total | First-pass rate | Substantive corrections | Minor-only corrections |
| --- | ---: | ---: | ---: | ---: | ---: |
| Easy | 11 | 13 | 84.6% | 1 | 1 |
| Medium | 21 | 29 | 72.4% | 5 | 3 |
| Hard | 14 | 23 | 60.9% | 8 | 1 |

## Per-problem decisions

| # | Problem | Difficulty | Reviewed approach IDs | First-pass issue | Severity | Correction | Final |
| ---: | --- | --- | --- | --- | --- | --- | --- |
| 335 | `self-crossing` | Hard | `check-spiral-crossing-patterns` | Approved first pass | None | None | Approved |
| 405 | `convert-a-number-to-hexadecimal` | Easy | `extract-hexadecimal-nibbles` | Approved first pass | None | None | Approved |
| 710 | `random-pick-with-blacklist` | Hard | `remap-blacklisted-prefix` | Approved first pass | None | None | Approved |
| 835 | `image-overlap` | Medium | `count-point-displacements, enumerate-translations` | Approved first pass | None | None | Approved |
| 883 | `projection-area-of-3d-shapes` | Easy | `count-visible-projections` | Approved first pass | None | None | Approved |
| 922 | `sort-array-by-parity-ii` | Easy | `two-pointer-in-place, separate-parity-slots` | Approved first pass | None | None | Approved |
| 923 | `3sum-with-multiplicity` | Medium | `frequency-combinations, sorted-two-pointers` | Approved first pass | None | None | Approved |
| 924 | `minimize-malware-spread` | Hard | `connected-components` | Approved first pass | None | None | Approved |
| 947 | `most-stones-removed-with-same-row-or-column` | Medium | `union-find-components` | Approved first pass | None | None | Approved |
| 995 | `minimum-number-of-k-consecutive-bit-flips` | Hard | `greedy-flip-parity` | Approved first pass | None | None | Approved |
| 1006 | `clumsy-factorial` | Medium | `precedence-aware-evaluation` | Flooring a signed negative intermediate could differ from applying the subtraction after the positive multiplication/division group. | Substantive | Explicitly evaluate each positive group before applying its sign. | Approved |
| 1012 | `numbers-with-repeated-digits` | Hard | `digit-dp-complement` | Approved first pass | None | None | Approved |
| 1019 | `next-greater-node-in-linked-list` | Medium | `monotonic-stack` | The O(n²) pointer-scan alternative risks timeouts at 10,000 nodes. | Substantive | Removed that uncommitted alternative; retained the O(n) monotonic-stack primary. | Approved |
| 1095 | `find-in-mountain-array` | Hard | `binary-search-by-slope` | Approved first pass | None | None | Approved |
| 1131 | `maximum-of-absolute-value-expression` | Medium | `signed-expression-extrema` | Approved first pass | None | None | Approved |
| 1157 | `online-majority-element-in-subarray` | Hard | `segment-tree-candidate-and-verify` | Approved first pass | None | None | Approved |
| 1185 | `day-of-the-week` | Easy | `gregorian-day-count` | Approved first pass | None | None | Approved |
| 1255 | `maximum-score-words-formed-by-letters` | Hard | `include-exclude-search` | Approved first pass | None | None | Approved |
| 1292 | `maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold` | Medium | `prefix-sums-binary-search` | Approved first pass | None | None | Approved |
| 1330 | `reverse-subarray-to-maximize-array-value` | Hard | `boundary-gain-scan` | Maximum Subarray does not teach reversal boundary gains. | Minor | Removed the weak related card. | Approved |
| 1464 | `maximum-product-of-two-elements-in-an-array` | Easy | `track-two-largest` | Maximum Product Subarray is a different optimization pattern. | Minor | Removed the weak related card. | Approved |
| 1494 | `parallel-courses-ii` | Hard | `bitmask-dynamic-programming` | Approved first pass | None | None | Approved |
| 1512 | `number-of-good-pairs` | Easy | `frequency-counting` | Approved first pass | None | None | Approved |
| 1605 | `find-valid-matrix-given-row-and-column-sums` | Medium | `greedy-row-column-balancing` | Approved first pass | None | None | Approved |
| 1685 | `sum-of-absolute-differences-in-a-sorted-array` | Medium | `prefix-sums` | Approved first pass | None | None | Approved |
| 1782 | `count-pairs-of-nodes` | Hard | `sorted-degrees-with-edge-correction` | Approved first pass | None | None | Approved |
| 1801 | `number-of-orders-in-the-backlog` | Medium | `two-heaps` | Approved first pass | None | None | Approved |
| 1830 | `minimum-number-of-operations-to-make-string-sorted` | Hard | `lexicographic-rank` | JavaScript modular factorial products can lose precision. | Substantive | Specified BigInt for intermediate modular multiplication. | Approved |
| 1847 | `closest-room` | Hard | `offline-size-sweep` | Unique room-ID rule was absent; an abstract ordered set was not implementable in all four standard runtimes at the stated bound. | Substantive | Added the official uniqueness rule to facts and stage; used compressed IDs plus a Fenwick tree for O(log n) predecessor/successor searches. | Approved |
| 1850 | `minimum-adjacent-swaps-to-reach-the-kth-smallest-number` | Medium | `successor-and-inversions` | Approved first pass | None | None | Approved |
| 1991 | `find-the-middle-index-in-array` | Easy | `running-sums` | Approved first pass | None | None | Approved |
| 2064 | `minimized-maximum-of-products-distributed-to-any-store` | Medium | `binary-search-maximum` | Approved first pass | None | None | Approved |
| 2065 | `maximum-path-quality-of-a-graph` | Hard | `bounded-depth-dfs` | Approved first pass | None | None | Approved |
| 2170 | `minimum-operations-to-make-the-array-alternating` | Medium | `top-frequency-pair` | Approved first pass | None | None | Approved |
| 2182 | `construct-string-with-repeat-limit` | Medium | `greedy-frequency-counts` | Approved first pass | None | None | Approved |
| 2222 | `number-of-ways-to-select-buildings` | Medium | `streaming-pair-counts, count-around-middle` | Approved first pass | None | None | Approved |
| 2225 | `find-players-with-zero-or-one-losses` | Medium | `count-losses-and-sort` | Approved first pass | None | None | Approved |
| 2259 | `remove-digit-from-number-to-maximize-result` | Easy | `greedy-left-to-right` | Approved first pass | None | None | Approved |
| 2398 | `maximum-number-of-robots-within-budget` | Hard | `sliding-window-monotonic-deque` | Approved first pass | None | None | Approved |
| 2421 | `number-of-good-paths` | Hard | `value-ordered-disjoint-set` | Approved first pass | None | None | Approved |
| 2447 | `number-of-subarrays-with-gcd-equal-to-k` | Medium | `extend-each-start` | Approved first pass | None | None | Approved |
| 2454 | `next-greater-element-iv` | Hard | `two-monotonic-stacks` | First-stack pops must be reversed before promotion or the waiting-second stack loses its ordering invariant. | Substantive | Added the temporary reversed promotion step; checked against direct search. | Approved |
| 2521 | `distinct-prime-factors-of-product-of-array` | Medium | `factor-and-collect` | The Count Primes card teaches a different task. | Minor | Removed the weak related card. | Approved |
| 2596 | `check-knight-tour-configuration` | Medium | `map-visits-and-check-moves` | Approved first pass | None | None | Approved |
| 2733 | `neither-minimum-nor-maximum` | Easy | `scan-extremes` | Approved first pass | None | None | Approved |
| 2771 | `longest-non-decreasing-subarray-from-two-arrays` | Medium | `two-state-dynamic-programming` | Longest Increasing Subsequence is noncontiguous and does not teach the two-choice local state. | Minor | Removed the weak related card. | Approved |
| 2807 | `insert-greatest-common-divisors-in-linked-list` | Medium | `in-place-adjacent-scan` | Reverse Linked List does not teach adjacent-pair GCD insertion. | Minor | Removed the weak related card. | Approved |
| 2956 | `find-common-elements-between-two-arrays` | Easy | `set-membership, direct-comparison` | Approved first pass | None | None | Approved |
| 2974 | `minimum-number-game` | Easy | `min-heap` | Approved first pass | None | None | Approved |
| 3040 | `maximum-number-of-operations-with-the-same-score-ii` | Medium | `interval-dp-by-score` | Memoized recursion can exceed Python's stack limit at n=2000. | Substantive | Specified iterative interval DP by increasing interval length. | Approved |
| 3049 | `earliest-second-to-mark-indices-ii` | Hard | `binary-search-greedy` | Used the latest rather than first change opportunity and understated per-check heap work. | Substantive | Use first eligible occurrence, reverse min-heap scheduling, 64-bit baseline cost, and O(n + m log² m) time. | Approved |
| 3084 | `count-substrings-starting-and-ending-with-given-character` | Medium | `count-matching-positions` | Approved first pass | None | None | Approved |
| 3092 | `most-frequent-ids` | Medium | `frequency-map-max-heap` | Approved first pass | None | None | Approved |
| 3138 | `minimum-length-of-anagram-concatenation` | Medium | `check-divisor-lengths` | Approved first pass | None | None | Approved |
| 3211 | `generate-binary-strings-without-adjacent-zeros` | Medium | `backtracking` | Approved first pass | None | None | Approved |
| 3241 | `time-taken-to-mark-all-nodes` | Hard | `rerooted-tree-dp` | Recursive rerooting could fail on a 100,000-node chain. | Substantive | Specified two iterative tree passes, including destination-node entry costs. | Approved |
| 3292 | `minimum-number-of-valid-strings-to-form-target-ii` | Hard | `z-matches-and-greedy` | Single rolling hash has a collision risk that can silently misclassify matches. | Substantive | Replaced the new, uncommitted approach with deterministic per-word Z matches and greedy coverage. | Approved |
| 3303 | `find-the-occurrence-of-first-almost-equal-substring` | Hard | `prefix-suffix-matches` | Approved first pass | None | None | Approved |
| 3304 | `find-the-k-th-character-in-string-game-i` | Easy | `count-set-bits` | Approved first pass | None | None | Approved |
| 3331 | `find-subtree-sizes-after-changes` | Medium | `nearest-ancestor-then-count` | Recursive tree traversals could fail on a 100,000-node chain. | Substantive | Specified iterative enter/exit ancestry tracking and reverse-order subtree accumulation. | Approved |
| 3395 | `subsequences-with-a-unique-middle-mode-i` | Hard | `center-and-frequency-counting` | The O(n²) claim lacked a concrete way to exclude other repeated values in the exactly-two-center case. | Substantive | Specified per-value collision subtraction and modular arithmetic; checked the counting cases exhaustively on small arrays. | Approved |
| 3403 | `find-the-lexicographically-largest-string-from-the-box-i` | Medium | `bounded-substring-scan` | Scanning suffix candidates when numFriends=1 can choose a substring that is not a valid one-piece split. | Substantive | Return the whole word for one friend; compare bounded candidates otherwise. | Approved |
| 3404 | `count-special-subsequences` | Medium | `reduced-ratio-sweep` | Approved first pass | None | None | Approved |
| 3407 | `substring-matching-pattern` | Easy | `prefix-and-suffix-search` | The generated description omitted the boolean return and explicit zero-or-more wildcard replacement rule. | Substantive | Expanded the original factual restatement and staged description against the official page; preserved the historical fact and draft. | Approved |
| 3426 | `manhattan-distances-of-all-arrangements-of-pieces` | Hard | `pair-contribution-counting` | Modular products can exceed JavaScript Number's exact integer range. | Substantive | Specified BigInt for JavaScript and 64-bit intermediates for Java/C++. | Approved |

## Focused independent checks

- Earliest Second to Mark Indices II: a reverse first-occurrence/min-heap feasibility model matched exhaustive action-state search for all prefixes in 800 random small cases. [Official problem hints](https://leetcode.com/problems/earliest-second-to-mark-indices-ii/) corroborate first occurrence, reverse scheduling, and saved work.
- Subsequences with a Unique Middle Mode I: center-frequency case counting matched exhaustive five-index subsequences in 3,500 random arrays.
- Minimum Number of Valid Strings II: per-word Z matches with greedy interval coverage matched exhaustive minimum-piece search in 5,000 random short cases.
- Next Greater Element IV: reverse-order stack promotion matched direct second-greater search in 5,000 random arrays.
- Closest Room: compressed-ID Fenwick predecessor/successor search matched direct eligible-room search in 3,000 random cases. The unique-ID rule is explicit in the [official description](https://leetcode.com/problems/closest-room/).
- Find the Lexicographically Largest String From the Box I: the corrected one-friend special case and bounded scan matched exhaustive splits in 3,000 random cases.
- Original Luna editorial fields in all 64 retained drafts were identical before and after Phase 1 metadata amendments. The replaced #2245 artifacts remain archived; #1685 was generated separately. The two Phase 2 factual amendments have their original facts archived under `catalog/drafts/pilot_1005/review_fact_originals/`, while original drafts and historical fingerprints are unchanged.

## Related cards, interfaces, and limits

All preliminary 36 related-card slug, title, and difficulty identities were checked against the existing supported catalog. Five weak links were removed; 31 remain. None of the retained cards requires pretending an unsupported problem has Coach coverage. The four-language submission shells retain their original verified Phase 1 declarations and passed Python AST, JavaScript syntax, Java compilation, and C++17 WSL checks. Class constructors, judge-provided MountainArray, ListNode contracts, result widths, and JavaScript precision were reviewed against facts and catalog conventions. For every one of the 65 table rows, byte-for-byte equivalence to the current interactive LeetCode editor snippets for Python, Java, JavaScript, and C++ remains unconfirmed (260 shell declarations total); no exact-parity claim is made. No known substantive signature discrepancy remains. Syntax checks and review do not establish correctness of future Policy 9 generated solutions.

All 65 staged records passed the existing structural draft validator and exact preserved fact fields after corrections. This ledger records independent editorial approval; importer approval provenance is set only during production promotion.
