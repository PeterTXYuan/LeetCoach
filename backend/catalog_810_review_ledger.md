# 745→810 independent Sol review ledger

The 65 Luna drafts and all 69 approaches were reviewed against the factual inputs, constraints, and four-language contracts. Original raw drafts and generation checkpoints remain untouched. Corrections are limited to staged copies; the single confirmed factual omission was also corrected in `facts_810`.

## First-pass result

**52/65 (80.0%)** approved without correction. Ten records had substantive algorithm, implementation-feasibility, or factual corrections; three had only weak related-card removals. Every staged record received final editorial approval.

| Difficulty | First pass | Total | Rate |
| --- | ---: | ---: | ---: |
| Easy | 12 | 12 | 100.0% |
| Medium | 25 | 32 | 78.1% |
| Hard | 15 | 21 | 71.4% |

## Per-problem decisions

| # | Problem | Difficulty | Canonical approaches | First-pass issue / severity | Correction | Final |
| ---: | --- | --- | --- | --- | --- | --- |
| 3245 | `alternating-groups-iii` | Hard | track-alternating-runs | Approved first pass | None | Approved |
| 868 | `binary-gap` | Easy | scan-bits | Approved first pass | None | Approved |
| 554 | `brick-wall` | Medium | count-shared-edges | Substantive: cumulative edge positions can exceed signed 32-bit range. | Specified 64-bit Java/C++ positions. | Approved |
| 1744 | `can-you-eat-your-favorite-candy-on-your-favorite-day` | Medium | prefix-sum-day-range | Minor: Subarray Sum Equals K was a loose prefix-sum link. | Removed weak related card. | Approved |
| 1461 | `check-if-a-string-contains-all-binary-codes-of-size-k` | Medium | rolling-window-bitmask | Approved first pass | None | Approved |
| 2828 | `check-if-a-string-is-an-acronym-of-words` | Easy | compare-initials | Approved first pass | None | Approved |
| 1697 | `checking-existence-of-edge-length-limited-paths` | Hard | offline-sorting-dsu | Approved first pass | None | Approved |
| 1755 | `closest-subsequence-sum` | Hard | meet-in-the-middle | Approved first pass | None | Approved |
| 3005 | `count-elements-with-maximum-frequency` | Easy | count-frequencies | Approved first pass | None | Approved |
| 2552 | `count-increasing-quadruplets` | Hard | middle-pair-counting | Approved first pass | None | Approved |
| 2801 | `count-stepping-numbers-in-range` | Hard | digit-dp-prefix-count | Approved first pass | None | Approved |
| 3320 | `count-the-number-of-winning-sequences` | Hard | dynamic-programming-by-score-and-last-move | Factual: original restatement described Bob scoring but omitted Alice scoring. | Corrected factual input, staged description, and verification timestamp. | Approved |
| 2196 | `create-binary-tree-from-descriptions` | Medium | map-nodes-and-find-root | Approved first pass | None | Approved |
| 697 | `degree-of-an-array` | Easy | track-value-spans | Approved first pass | None | Approved |
| 2453 | `destroy-sequential-targets` | Medium | group-by-remainder | Approved first pass | None | Approved |
| 2894 | `divisible-and-non-divisible-sums-difference` | Easy | arithmetic-series | Approved first pass | None | Approved |
| 2352 | `equal-row-and-column-pairs` | Medium | row-frequency-map | Approved first pass | None | Approved |
| 587 | `erect-the-fence` | Hard | monotonic-chain | Approved first pass | None | Approved |
| 2732 | `find-a-good-subset-of-the-matrix` | Hard | row-bitmask-pairs | Approved first pass | None | Approved |
| 3154 | `find-number-of-ways-to-reach-the-k-th-stair` | Hard | count-up-and-down-gaps | Approved first pass | None | Approved |
| 1237 | `find-positive-integer-solution-for-a-given-equation` | Medium | staircase-search, exhaustive-search | Substantive: equality branch did not say how pointers progress. | Advance both coordinates after recording a match. | Approved |
| 2058 | `find-the-minimum-and-maximum-number-of-nodes-between-critical-points` | Medium | single-pass-scan | Approved first pass | None | Approved |
| 3149 | `find-the-minimum-cost-array-permutation` | Hard | bitmask-dp | Approved first pass | None | Approved |
| 3160 | `find-the-number-of-distinct-colors-among-the-balls` | Medium | frequency-maps | Approved first pass | None | Approved |
| 2812 | `find-the-safest-path-in-a-grid` | Medium | max-heap-bottleneck-path, binary-search-safeness | Approved first pass | None | Approved |
| 2639 | `find-the-width-of-columns-of-a-grid` | Easy | scan-column-widths | Approved first pass | None | Approved |
| 1477 | `find-two-non-overlapping-sub-arrays-each-with-target-sum` | Medium | sliding-window-prefix-best | Approved first pass | None | Approved |
| 475 | `heaters` | Medium | nearest-heater-binary-search | Approved first pass | None | Approved |
| 668 | `kth-smallest-number-in-multiplication-table` | Hard | binary-search-value | Approved first pass | None | Approved |
| 873 | `length-of-longest-fibonacci-subsequence` | Medium | pairwise-dynamic-programming | Approved first pass | None | Approved |
| 522 | `longest-uncommon-subsequence-ii` | Medium | check-candidates | Substantive: returning the first qualifying string can miss a longer answer. | Track the maximum valid length. | Approved |
| 840 | `magic-squares-in-grid` | Medium | check-each-subgrid | Approved first pass | None | Approved |
| 3387 | `maximize-amount-after-two-days-of-conversions` | Medium | weighted-graph-traversal | Approved first pass | None | Approved |
| 2202 | `maximize-the-topmost-element-after-k-moves` | Medium | prefix-candidates | Substantive: single-element exact-move parity was omitted. | Added singleton parity and exact prefix candidates. | Approved |
| 1938 | `maximum-genetic-difference-query` | Hard | dfs-with-bitwise-trie | Substantive: Python recursion would exceed its depth limit at 100,000 nodes. | Changed traversal guidance to iterative enter/exit events. | Approved |
| 1691 | `maximum-height-by-stacking-cuboids` | Hard | sorted-dimensions-dynamic-programming | Approved first pass | None | Approved |
| 1297 | `maximum-number-of-occurrences-of-a-substring` | Medium | count-min-size-windows | Approved first pass | None | Approved |
| 3038 | `maximum-number-of-operations-with-the-same-score-i` | Easy | simulate-from-start | Approved first pass | None | Approved |
| 1456 | `maximum-number-of-vowels-in-a-substring-of-given-length` | Medium | sliding-window | Approved first pass | None | Approved |
| 2130 | `maximum-twin-sum-of-a-linked-list` | Medium | reverse-second-half, store-values | Approved first pass | None | Approved |
| 2939 | `maximum-xor-product` | Medium | greedy-bit-balancing | Approved first pass | None | Approved |
| 1675 | `minimize-deviation-in-array` | Hard | greedy-max-heap | Substantive: odd values were incorrectly said to normalize to a largest reachable odd value. | Clarified that normalized odd inputs become even. | Approved |
| 2448 | `minimum-cost-to-make-array-equal` | Hard | weighted-median | Approved first pass | None | Approved |
| 1320 | `minimum-distance-to-type-a-word-using-two-fingers` | Hard | rolling-dynamic-programming | Minor: Edit Distance was only a generic DP link. | Removed weak related card. | Approved |
| 2952 | `minimum-number-of-coins-to-be-added` | Medium | greedy-coverage | Approved first pass | None | Approved |
| 2870 | `minimum-number-of-operations-to-make-array-empty` | Medium | count-value-frequencies | Approved first pass | None | Approved |
| 1963 | `minimum-number-of-swaps-to-make-the-string-balanced` | Medium | maximum-prefix-deficit | Approved first pass | None | Approved |
| 3065 | `minimum-operations-to-exceed-threshold-value-i` | Easy | count-values-below-threshold | Approved first pass | None | Approved |
| 3191 | `minimum-operations-to-make-binary-array-elements-equal-to-one-i` | Medium | forced-left-to-right-greedy | Approved first pass | None | Approved |
| 2366 | `minimum-replacements-to-sort-the-array` | Hard | right-to-left-greedy | Substantive: floor(value/parts) was incorrectly called the largest balanced part; weak related card. | Corrected the bound to the smallest part; removed weak card. | Approved |
| 1529 | `minimum-suffix-flips` | Medium | count-target-transitions | Approved first pass | None | Approved |
| 556 | `next-greater-element-iii` | Medium | next-permutation | Approved first pass | None | Approved |
| 2748 | `number-of-beautiful-pairs` | Easy | check-each-pair | Approved first pass | None | Approved |
| 1473 | `paint-house-iii` | Hard | neighborhood-count-dp | Minor: Min Cost Climbing Stairs was only a generic DP link. | Removed weak related card. | Approved |
| 2522 | `partition-string-into-substrings-with-values-at-most-k` | Medium | greedy-longest-prefix | Approved first pass | None | Approved |
| 830 | `positions-of-large-groups` | Easy | scan-runs | Approved first pass | None | Approved |
| 937 | `reorder-data-in-log-files` | Medium | stable-sort-by-log-type | Substantive: digit-log order relies on sort stability, which C++ std::sort lacks. | Specified stable sort or separate digit logs. | Approved |
| 3276 | `select-cells-in-grid-with-maximum-score` | Hard | row-mask-dynamic-programming | Approved first pass | None | Approved |
| 821 | `shortest-distance-to-a-character` | Easy | two-direction-sweeps, binary-search-occurrences | Approved first pass | None | Approved |
| 864 | `shortest-path-to-get-all-keys` | Hard | bfs-position-key-mask | Approved first pass | None | Approved |
| 1834 | `single-threaded-cpu` | Medium | arrival-sort-min-heap | Substantive: simulated time can exceed 32-bit range. | Specified 64-bit Java/C++ clock. | Approved |
| 2132 | `stamping-the-grid` | Hard | prefix-sum-difference-array | Approved first pass | None | Approved |
| 2558 | `take-gifts-from-the-richest-pile` | Easy | max-heap | Approved first pass | None | Approved |
| 1942 | `the-number-of-the-smallest-unoccupied-chair` | Medium | event-sweep-with-min-heaps | Approved first pass | None | Approved |
| 1996 | `the-number-of-weak-characters-in-the-game` | Medium | sort-and-scan-by-attack-groups | Approved first pass | None | Approved |

## Review scope and limits

- The Hard-problem review checked the stated invariant or state, maximum constraints, arithmetic bounds, recursion risk, and complexity explanations. In particular, the DFS trie, circular alternating-run aggregation, bitmask cycle DP, score-difference DP, and 2D coverage algorithms were assessed. This is editorial review, not an execution proof of 69 future generated solutions.
- The 61 preliminary related cards were checked for relevance and catalog identity. Four weak cards were removed, leaving 57 cards and 11 intentional links outside the supported catalog. The Practice action opens the official URL and does not claim Coach coverage.
- Submission contract names, parameters, return shapes, and judge-supplied `TreeNode`, `ListNode`, and `CustomFunction` types were cross-checked against facts and catalog conventions. Shell syntax/compilation is checked separately. Exact official editor text for every language/problem was not available, so exact editor equivalence is not claimed.
- The original assembled drafts were compared with related-card-amended drafts: generated editorial fields were unchanged in all 65 records. The only other difference was whitespace in the Maximum Height by Stacking Cuboids title. The corrected Count Winning Sequences facts now differ from its historical generator fingerprint; the original checkpoint is retained as historical generation evidence and must not be used to regenerate this corrected staged record.
- Review/correction token usage for this parent session is not exposed by the local generator checkpoints; no numeric total is claimed. No new Codex CLI editorial generation or Groq calls were made.
