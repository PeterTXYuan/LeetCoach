# 810→875 independent Sol review ledger

The current GPT-6 Sol session reviewed all 65 Luna drafts and 69 original approaches against their factual inputs, constraints, generated reasoning, and language contracts. Only staged copies were corrected. One invalid alternative approach was removed, leaving 68 approved approaches. Original assembled drafts, reconstructed payloads, checkpoints, and usage records remain under the ignored pilot directory.

## First-pass outcome

**48/65 (73.8%)** were approved without correction. **13** needed substantive algorithm, factual, complexity, or implementation-feasibility corrections; **4** needed only teaching or related-card wording changes. All 65 staged records now have an explicit independent review decision.

| Difficulty | First pass | Total | First-pass rate | Substantive corrections | Minor-only corrections |
| --- | ---: | ---: | ---: | ---: | ---: |
| Easy | 11 | 15 | 73.3% | 2 | 2 |
| Medium | 25 | 28 | 89.3% | 2 | 1 |
| Hard | 12 | 22 | 54.5% | 9 | 1 |

## Per-problem decisions

| # | Problem | Difficulty | Reviewed canonical approach IDs | First-pass issue | Severity | Correction | Final |
| ---: | --- | --- | --- | --- | --- | --- | --- |
| 3110 | `score-of-a-string` | Easy | `adjacent-pair-scan` | Approved first pass | None | None | Approved |
| 3343 | `count-number-of-balanced-permutations` | Hard | `parity-slot-dynamic-programming` | Parity DP omitted the exact combinatorial placement weight. | Minor | Explained remaining-slot binomial choices and the state derivation. | Approved |
| 1621 | `number-of-sets-of-k-non-overlapping-line-segments` | Medium | `binomial-endpoint-count` | Approved first pass | None | None | Approved |
| 3297 | `count-substrings-that-can-be-rearranged-to-contain-a-string-i` | Medium | `sliding-window-count` | Approved first pass | None | None | Approved |
| 857 | `minimum-cost-to-hire-k-workers` | Hard | `ratio-sweep-quality-heap` | Approved first pass | None | None | Approved |
| 2860 | `happy-students` | Medium | `sort-and-check-boundaries` | Approved first pass | None | None | Approved |
| 1889 | `minimum-space-wasted-from-packaging` | Hard | `sorted-prefix-sums` | Approved first pass | None | None | Approved |
| 390 | `elimination-game` | Medium | `iterative-survivor-tracking` | Approved first pass | None | None | Approved |
| 731 | `my-calendar-ii` | Medium | `track-double-booked-intervals` | Approved first pass | None | None | Approved |
| 913 | `cat-and-mouse` | Hard | `retrograde-game-bfs` | Retrograde description did not specify legal cat degrees and terminal seeding. | Substantive | Specified cat-excluded moves, terminal states, and reverse outcome propagation. | Approved |
| 526 | `beautiful-arrangement` | Medium | `bitmask-dynamic-programming` | Approved first pass | None | None | Approved |
| 1887 | `reduction-operations-to-make-the-array-elements-equal` | Medium | `sort-and-count-levels` | Approved first pass | None | None | Approved |
| 1478 | `allocate-mailboxes` | Hard | `interval-cost-dynamic-programming` | Approved first pass | None | None | Approved |
| 2076 | `process-restricted-friend-requests` | Hard | `disjoint-set-with-restriction-checks` | Approved first pass | None | None | Approved |
| 3209 | `number-of-subarrays-with-and-value-of-k` | Hard | `compressed-and-counts` | Approved first pass | None | None | Approved |
| 2920 | `maximum-points-after-collecting-coins-from-all-nodes` | Hard | `tree-dp-by-halving-count` | Recursive tree DP fails on a 100,000-node chain; log C bound omitted C=0. | Substantive | Specified iterative postorder DP and a bound valid at zero coins. | Approved |
| 470 | `implement-rand10-using-rand7` | Medium | `rejection-sampling` | Approved first pass | None | None | Approved |
| 1296 | `divide-array-in-sets-of-k-consecutive-numbers` | Medium | `greedy-smallest-first` | Approved first pass | None | None | Approved |
| 2477 | `minimum-fuel-cost-to-report-to-the-capital` | Medium | `subtree-fuel-count` | Tree postorder guidance could trigger recursion failure on 100,000 cities. | Substantive | Specified iterative parent/order construction and reverse aggregation. | Approved |
| 501 | `find-mode-in-binary-search-tree` | Easy | `inorder-run-counting, frequency-map` | Description omitted the return goal; recursive traversals risk Python failure on 10,000-node skewed trees. | Substantive | Restored the goal and made both traversals iterative. | Approved |
| 2644 | `find-the-maximum-divisibility-score` | Easy | `count-each-divisor` | Approved first pass | None | None | Approved |
| 633 | `sum-of-square-numbers` | Medium | `two-pointer-search` | Approved first pass | None | None | Approved |
| 920 | `number-of-music-playlists` | Hard | `dynamic-programming-by-used-songs` | Approved first pass | None | None | Approved |
| 2716 | `minimize-string-length` | Easy | `count-distinct-characters` | Approach-neutral description disclosed the answer directly. | Minor | Restated the allowed operation and objective without its solution. | Approved |
| 720 | `longest-word-in-dictionary` | Medium | `sorted-prefix-check` | Approved first pass | None | None | Approved |
| 1614 | `maximum-nesting-depth-of-the-parentheses` | Easy | `single-pass-depth-count` | Approved first pass | None | None | Approved |
| 1883 | `minimum-skips-to-arrive-at-meeting-on-time` | Hard | `dynamic-programming-by-skips` | Floating elapsed-time rounding risks boundary errors; the time product may exceed 32-bit. | Substantive | Specified integer distance units and wide arithmetic. | Approved |
| 2908 | `minimum-sum-of-mountain-triplets-i` | Easy | `scan-middle-minima` | Claimed O(n) time and O(1) space for repeated left/right scans. | Substantive | Used a correct O(n²) time, O(1) space scan within the 50-element bound. | Approved |
| 1604 | `alert-using-same-key-card-three-or-more-times-in-a-one-hour-period` | Medium | `sort-times-per-employee` | Approved first pass | None | None | Approved |
| 1488 | `avoid-flood-in-the-city` | Medium | `greedy-earliest-deadline` | Ordered-set dry-day plan was not portable to Python/JavaScript; Task Scheduler card was weak. | Substantive | Changed to a next-rain deadline min heap and removed the card. | Approved |
| 773 | `sliding-puzzle` | Hard | `breadth-first-search` | Approved first pass | None | None | Approved |
| 2961 | `double-modular-exponentiation` | Medium | `binary-modular-exponentiation` | Approved first pass | None | None | Approved |
| 2591 | `distribute-money-to-maximum-children` | Easy | `greedy-reserve-and-upgrade` | Approved first pass | None | None | Approved |
| 2606 | `find-the-substring-with-maximum-cost` | Medium | `kadane-maximum-subarray` | Approved first pass | None | None | Approved |
| 1668 | `maximum-repeating-substring` | Easy | `scan-starts-and-count` | Approved first pass | None | None | Approved |
| 1960 | `maximum-product-of-the-length-of-two-palindromic-substrings` | Hard | `manacher-boundary-sweep` | Boundary sweep did not say how shorter odd palindromes are propagated to adjacent boundaries. | Substantive | Added radius shrink-by-two propagation and prefix/suffix maxima. | Approved |
| 2099 | `find-subsequence-of-length-k-with-the-largest-sum` | Easy | `size-k-min-heap, sort-indices-by-value` | Approved first pass | None | None | Approved |
| 1551 | `minimum-operations-to-make-array-equal` | Medium | `conservation-and-excess` | Approved first pass | None | None | Approved |
| 3307 | `find-the-k-th-character-in-string-game-ii` | Hard | `reverse-position-tracking` | Naive length doubling across 100 operations can overflow 64-bit types. | Substantive | Stop length growth at the first operation reaching k and trace only that prefix backward. | Approved |
| 2660 | `determine-the-winner-of-a-bowling-game` | Easy | `single-pass-scoring` | Approved first pass | None | None | Approved |
| 2154 | `keep-multiplying-found-values-by-two` | Easy | `hash-set-membership` | Approved first pass | None | None | Approved |
| 2172 | `maximum-and-sum-of-array` | Hard | `bitmask-dynamic-programming` | A mask over used nums values cannot determine per-slot occupancy. | Substantive | Replaced it with a two-seat-per-slot occupancy mask and corrected complexity. | Approved |
| 837 | `new-21-game` | Medium | `sliding-window-dynamic-programming` | Approved first pass | None | None | Approved |
| 2528 | `maximize-the-minimum-powered-city` | Hard | `binary-search-greedy` | Approved first pass | None | None | Approved |
| 2740 | `find-the-value-of-the-partition` | Medium | `sort-and-scan` | Approved first pass | None | None | Approved |
| 1626 | `best-team-with-no-conflicts` | Medium | `age-sorted-dynamic-programming` | Approved first pass | None | None | Approved |
| 3175 | `find-the-first-player-to-win-k-games-in-a-row` | Medium | `track-current-winner` | Approved first pass | None | None | Approved |
| 2156 | `find-substring-with-given-hash-value` | Hard | `reverse-rolling-hash` | Approved first pass | None | None | Approved |
| 2488 | `count-subarrays-with-median-k` | Hard | `balance-around-k` | Approved first pass | None | None | Approved |
| 754 | `reach-a-number` | Medium | `triangular-sum-parity` | Related card covered a different move model too loosely. | Minor | Removed the weak recommendation. | Approved |
| 3122 | `minimum-number-of-operations-to-satisfy-conditions` | Medium | `column-digit-dynamic-programming` | Approved first pass | None | None | Approved |
| 3411 | `maximum-subarray-with-equal-products` | Easy | `enumerate-subarrays-by-prime-exponents` | Approved first pass | None | None | Approved |
| 2478 | `number-of-beautiful-partitions` | Hard | `rolling-prefix-dp` | Approved first pass | None | None | Approved |
| 1855 | `maximum-distance-between-a-pair-of-values` | Medium | `two-pointer-scan, binary-search-furthest-match` | Approved first pass | None | None | Approved |
| 3219 | `minimum-cost-for-cutting-cake-ii` | Hard | `descending-cost-greedy` | Approved first pass | None | None | Approved |
| 3372 | `maximize-the-number-of-target-nodes-after-connecting-trees-i` | Medium | `all-sources-bfs` | Approved first pass | None | None | Approved |
| 908 | `smallest-range-i` | Easy | `range-shrinkage` | Description said exactly once where the task says at most once. | Minor | Restored the source wording; x=0 made the outcome equivalent. | Approved |
| 3091 | `apply-operations-to-make-sum-of-array-greater-than-or-equal-to-k` | Medium | `sqrt-value-search` | Approved first pass | None | None | Approved |
| 2386 | `find-the-k-sum-of-an-array` | Hard | `heap-enumeration` | Best-first loss enumeration lacked the transitions needed to preserve ranked sums and multiplicity. | Substantive | Added exact heap transitions and 64-bit sum guidance. | Approved |
| 3041 | `maximize-consecutive-elements-in-an-array-after-modification` | Hard | `sorted-dynamic-programming` | DP update order could reuse one element in both the x and x+1 states. | Substantive | Specified x+1-before-x updates using the old x state. | Approved |
| 3033 | `modify-the-matrix` | Easy | `column-maxima-then-copy` | Approved first pass | None | None | Approved |
| 561 | `array-partition` | Easy | `sort-and-pair` | Approved first pass | None | None | Approved |
| 811 | `subdomain-visit-count` | Medium | `suffix-count-map` | Approved first pass | None | None | Approved |
| 2845 | `count-of-interesting-subarrays` | Medium | `prefix-residue-frequency` | Approved first pass | None | None | Approved |
| 972 | `equal-rational-numbers` | Hard | `exact-fraction` | Alternative compared integer parts before decimal expansion, failing 0.9(9) = 1.; primary omitted wide-integer needs. | Substantive | Removed invalid alternative and specified exact wide arithmetic in all four languages. | Approved |

## Focused independent checks

- Small reference implementations matched brute force on 180 Maximum AND Sum cases, 120 consecutive-element cases, 150 K-Sum cases, 150 Minimum Skips cases, and 60 Balanced Permutations cases. These checks support the editorial invariants; they do not execute a future Policy 9 Full Solution.
- Cat and Mouse: reviewed mouse/cat/turn states, legal cat moves excluding hole 0, terminal-state seeding, win/loss propagation, and unresolved draws. Maximum Product of Odd Palindromes: reviewed radius propagation to adjacent boundaries before prefix/suffix maxima. Equal Rational Numbers: checked the 0.9(9) = 1. edge and exact-integer requirements.
- The 53 preliminary related cards were checked for unique slugs, supported-catalog title/difficulty identity, and easier/similar/harder grouping. Two loose cards were removed, leaving 51. Seven external links were checked against accessible official problem pages; the current Practice button opens the official slug URL in a new tab without claiming LeetCoach coverage.
- Best-effort signature review covers names, arity, return shapes, class constructors, judge APIs/types, 64-bit outputs, and 260 parse/compile checks. The public description pages do not prove byte-for-byte equivalence with every current interactive editor stub; exact official verification remains unavailable for some languages.

## Approval boundary

Every staged record remains `provenance.reviewed: false` in this ledger. The explicit independent editorial decision above permits promotion into approved copies after final validation, database backup, and an importer plan of exactly 65 creates with no unrelated mutation. This does not certify correctness of future Groq-generated implementations.
