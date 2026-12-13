# LeetCoach 745→810: Phase 1 Luna generation

Date: 2026-12-12 (America/Los_Angeles)

## Status

**READY FOR INDEPENDENT SOL REVIEW — 810 BATCH.** All 65 facts and 65 unapproved Luna drafts exist and passed the deterministic checks listed below. This is a Phase 1 handoff, not editorial approval or production import.

## Selection and source review

- Baseline: 705 approved JSON records plus 40 legacy seed problems = 745 real problems; 2,980 real-problem language templates. No approved file or production database row was changed.
- Random selection: 1,843 eligible slugs from the intersection of [public slug source](https://github.com/nkoepke/LeetCodeProblems/blob/main/leetcode_problem_slugs.json) and [public candidate metadata](https://github.com/mcaupybugs/leetcode-problems-db/blob/master/merged_problems.json), excluding all 745 existing slugs. Python `Random(745810).shuffle(sorted(pool))` selected the first 65. Source SHA-256 values and selected order are in `selection_manifest.json`; the eligible slug pool is retained locally. The pool is incomplete and the draw is **not** uniform over all LeetCode problems.
- Every selected public official problem page was inspected for the number, title, difficulty, task rules, examples, and constraints; inaccessible `/description/` views were checked through another official page path or indexed official result. The factual JSONs contain original task restatements, official numeric example inputs/outputs, source URLs, reviewed provenance, and notes that claim no LeetCode redistribution license. The temporary third-party data file containing problem prose was removed after transcribing factual fields; only a minimal local slug/related-card index remains.
- Draw distribution: **12 Easy, 32 Medium, 21 Hard**. No difficulty or topic quota was applied. Frequent source topics: Array 46, Hash Table 18, String 16, Dynamic Programming 13, Greedy 12, Bit Manipulation 11, Math 10, Sorting 10, Two Pointers 9, Matrix 8. Topics overlap, so counts exceed 65.
- Facts contain **156 examples** and **232 constraint entries**. No time/memory limits were invented. No mandatory complexity requirement was found on these public pages; those fields remain null.

| # | Official problem | Difficulty |
| ---: | --- | --- |
| 1938 | [Maximum Genetic Difference Query](https://leetcode.com/problems/maximum-genetic-difference-query/) (`maximum-genetic-difference-query`) | Hard |
| 1529 | [Minimum Suffix Flips](https://leetcode.com/problems/minimum-suffix-flips/) (`minimum-suffix-flips`) | Medium |
| 864 | [Shortest Path to Get All Keys](https://leetcode.com/problems/shortest-path-to-get-all-keys/) (`shortest-path-to-get-all-keys`) | Hard |
| 2196 | [Create Binary Tree From Descriptions](https://leetcode.com/problems/create-binary-tree-from-descriptions/) (`create-binary-tree-from-descriptions`) | Medium |
| 2552 | [Count Increasing Quadruplets](https://leetcode.com/problems/count-increasing-quadruplets/) (`count-increasing-quadruplets`) | Hard |
| 3160 | [Find the Number of Distinct Colors Among the Balls](https://leetcode.com/problems/find-the-number-of-distinct-colors-among-the-balls/) (`find-the-number-of-distinct-colors-among-the-balls`) | Medium |
| 2894 | [Divisible and Non-divisible Sums Difference](https://leetcode.com/problems/divisible-and-non-divisible-sums-difference/) (`divisible-and-non-divisible-sums-difference`) | Easy |
| 1691 | [Maximum Height by Stacking Cuboids](https://leetcode.com/problems/maximum-height-by-stacking-cuboids/) (`maximum-height-by-stacking-cuboids`) | Hard |
| 3154 | [Find Number of Ways to Reach the K-th Stair](https://leetcode.com/problems/find-number-of-ways-to-reach-the-k-th-stair/) (`find-number-of-ways-to-reach-the-k-th-stair`) | Hard |
| 868 | [Binary Gap](https://leetcode.com/problems/binary-gap/) (`binary-gap`) | Easy |
| 1942 | [The Number of the Smallest Unoccupied Chair](https://leetcode.com/problems/the-number-of-the-smallest-unoccupied-chair/) (`the-number-of-the-smallest-unoccupied-chair`) | Medium |
| 587 | [Erect the Fence](https://leetcode.com/problems/erect-the-fence/) (`erect-the-fence`) | Hard |
| 3005 | [Count Elements With Maximum Frequency](https://leetcode.com/problems/count-elements-with-maximum-frequency/) (`count-elements-with-maximum-frequency`) | Easy |
| 697 | [Degree of an Array](https://leetcode.com/problems/degree-of-an-array/) (`degree-of-an-array`) | Easy |
| 830 | [Positions of Large Groups](https://leetcode.com/problems/positions-of-large-groups/) (`positions-of-large-groups`) | Easy |
| 522 | [Longest Uncommon Subsequence II](https://leetcode.com/problems/longest-uncommon-subsequence-ii/) (`longest-uncommon-subsequence-ii`) | Medium |
| 3191 | [Minimum Operations to Make Binary Array Elements Equal to One I](https://leetcode.com/problems/minimum-operations-to-make-binary-array-elements-equal-to-one-i/) (`minimum-operations-to-make-binary-array-elements-equal-to-one-i`) | Medium |
| 2366 | [Minimum Replacements to Sort the Array](https://leetcode.com/problems/minimum-replacements-to-sort-the-array/) (`minimum-replacements-to-sort-the-array`) | Hard |
| 2870 | [Minimum Number of Operations to Make Array Empty](https://leetcode.com/problems/minimum-number-of-operations-to-make-array-empty/) (`minimum-number-of-operations-to-make-array-empty`) | Medium |
| 2558 | [Take Gifts From the Richest Pile](https://leetcode.com/problems/take-gifts-from-the-richest-pile/) (`take-gifts-from-the-richest-pile`) | Easy |
| 1675 | [Minimize Deviation in Array](https://leetcode.com/problems/minimize-deviation-in-array/) (`minimize-deviation-in-array`) | Hard |
| 2828 | [Check if a String Is an Acronym of Words](https://leetcode.com/problems/check-if-a-string-is-an-acronym-of-words/) (`check-if-a-string-is-an-acronym-of-words`) | Easy |
| 1456 | [Maximum Number of Vowels in a Substring of Given Length](https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/) (`maximum-number-of-vowels-in-a-substring-of-given-length`) | Medium |
| 2732 | [Find a Good Subset of the Matrix](https://leetcode.com/problems/find-a-good-subset-of-the-matrix/) (`find-a-good-subset-of-the-matrix`) | Hard |
| 1477 | [Find Two Non-overlapping Sub-arrays Each With Target Sum](https://leetcode.com/problems/find-two-non-overlapping-sub-arrays-each-with-target-sum/) (`find-two-non-overlapping-sub-arrays-each-with-target-sum`) | Medium |
| 2448 | [Minimum Cost to Make Array Equal](https://leetcode.com/problems/minimum-cost-to-make-array-equal/) (`minimum-cost-to-make-array-equal`) | Hard |
| 1755 | [Closest Subsequence Sum](https://leetcode.com/problems/closest-subsequence-sum/) (`closest-subsequence-sum`) | Hard |
| 937 | [Reorder Data in Log Files](https://leetcode.com/problems/reorder-data-in-log-files/) (`reorder-data-in-log-files`) | Medium |
| 2202 | [Maximize the Topmost Element After K Moves](https://leetcode.com/problems/maximize-the-topmost-element-after-k-moves/) (`maximize-the-topmost-element-after-k-moves`) | Medium |
| 668 | [Kth Smallest Number in Multiplication Table](https://leetcode.com/problems/kth-smallest-number-in-multiplication-table/) (`kth-smallest-number-in-multiplication-table`) | Hard |
| 2058 | [Find the Minimum and Maximum Number of Nodes Between Critical Points](https://leetcode.com/problems/find-the-minimum-and-maximum-number-of-nodes-between-critical-points/) (`find-the-minimum-and-maximum-number-of-nodes-between-critical-points`) | Medium |
| 3387 | [Maximize Amount After Two Days of Conversions](https://leetcode.com/problems/maximize-amount-after-two-days-of-conversions/) (`maximize-amount-after-two-days-of-conversions`) | Medium |
| 2812 | [Find the Safest Path in a Grid](https://leetcode.com/problems/find-the-safest-path-in-a-grid/) (`find-the-safest-path-in-a-grid`) | Medium |
| 2939 | [Maximum Xor Product](https://leetcode.com/problems/maximum-xor-product/) (`maximum-xor-product`) | Medium |
| 2352 | [Equal Row and Column Pairs](https://leetcode.com/problems/equal-row-and-column-pairs/) (`equal-row-and-column-pairs`) | Medium |
| 1237 | [Find Positive Integer Solution for a Given Equation](https://leetcode.com/problems/find-positive-integer-solution-for-a-given-equation/) (`find-positive-integer-solution-for-a-given-equation`) | Medium |
| 2639 | [Find the Width of Columns of a Grid](https://leetcode.com/problems/find-the-width-of-columns-of-a-grid/) (`find-the-width-of-columns-of-a-grid`) | Easy |
| 2522 | [Partition String Into Substrings With Values at Most K](https://leetcode.com/problems/partition-string-into-substrings-with-values-at-most-k/) (`partition-string-into-substrings-with-values-at-most-k`) | Medium |
| 1996 | [The Number of Weak Characters in the Game](https://leetcode.com/problems/the-number-of-weak-characters-in-the-game/) (`the-number-of-weak-characters-in-the-game`) | Medium |
| 2130 | [Maximum Twin Sum of a Linked List](https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/) (`maximum-twin-sum-of-a-linked-list`) | Medium |
| 1697 | [Checking Existence of Edge Length Limited Paths](https://leetcode.com/problems/checking-existence-of-edge-length-limited-paths/) (`checking-existence-of-edge-length-limited-paths`) | Hard |
| 556 | [Next Greater Element III](https://leetcode.com/problems/next-greater-element-iii/) (`next-greater-element-iii`) | Medium |
| 1744 | [Can You Eat Your Favorite Candy on Your Favorite Day?](https://leetcode.com/problems/can-you-eat-your-favorite-candy-on-your-favorite-day/) (`can-you-eat-your-favorite-candy-on-your-favorite-day`) | Medium |
| 1834 | [Single-Threaded CPU](https://leetcode.com/problems/single-threaded-cpu/) (`single-threaded-cpu`) | Medium |
| 1963 | [Minimum Number of Swaps to Make the String Balanced](https://leetcode.com/problems/minimum-number-of-swaps-to-make-the-string-balanced/) (`minimum-number-of-swaps-to-make-the-string-balanced`) | Medium |
| 1297 | [Maximum Number of Occurrences of a Substring](https://leetcode.com/problems/maximum-number-of-occurrences-of-a-substring/) (`maximum-number-of-occurrences-of-a-substring`) | Medium |
| 1320 | [Minimum Distance to Type a Word Using Two Fingers](https://leetcode.com/problems/minimum-distance-to-type-a-word-using-two-fingers/) (`minimum-distance-to-type-a-word-using-two-fingers`) | Hard |
| 2801 | [Count Stepping Numbers in Range](https://leetcode.com/problems/count-stepping-numbers-in-range/) (`count-stepping-numbers-in-range`) | Hard |
| 3245 | [Alternating Groups III](https://leetcode.com/problems/alternating-groups-iii/) (`alternating-groups-iii`) | Hard |
| 1473 | [Paint House III](https://leetcode.com/problems/paint-house-iii/) (`paint-house-iii`) | Hard |
| 873 | [Length of Longest Fibonacci Subsequence](https://leetcode.com/problems/length-of-longest-fibonacci-subsequence/) (`length-of-longest-fibonacci-subsequence`) | Medium |
| 2952 | [Minimum Number of Coins to be Added](https://leetcode.com/problems/minimum-number-of-coins-to-be-added/) (`minimum-number-of-coins-to-be-added`) | Medium |
| 821 | [Shortest Distance to a Character](https://leetcode.com/problems/shortest-distance-to-a-character/) (`shortest-distance-to-a-character`) | Easy |
| 2748 | [Number of Beautiful Pairs](https://leetcode.com/problems/number-of-beautiful-pairs/) (`number-of-beautiful-pairs`) | Easy |
| 840 | [Magic Squares In Grid](https://leetcode.com/problems/magic-squares-in-grid/) (`magic-squares-in-grid`) | Medium |
| 554 | [Brick Wall](https://leetcode.com/problems/brick-wall/) (`brick-wall`) | Medium |
| 3149 | [Find the Minimum Cost Array Permutation](https://leetcode.com/problems/find-the-minimum-cost-array-permutation/) (`find-the-minimum-cost-array-permutation`) | Hard |
| 3320 | [Count The Number of Winning Sequences](https://leetcode.com/problems/count-the-number-of-winning-sequences/) (`count-the-number-of-winning-sequences`) | Hard |
| 3065 | [Minimum Operations to Exceed Threshold Value I](https://leetcode.com/problems/minimum-operations-to-exceed-threshold-value-i/) (`minimum-operations-to-exceed-threshold-value-i`) | Easy |
| 1461 | [Check If a String Contains All Binary Codes of Size K](https://leetcode.com/problems/check-if-a-string-contains-all-binary-codes-of-size-k/) (`check-if-a-string-contains-all-binary-codes-of-size-k`) | Medium |
| 3276 | [Select Cells in Grid With Maximum Score](https://leetcode.com/problems/select-cells-in-grid-with-maximum-score/) (`select-cells-in-grid-with-maximum-score`) | Hard |
| 2453 | [Destroy Sequential Targets](https://leetcode.com/problems/destroy-sequential-targets/) (`destroy-sequential-targets`) | Medium |
| 3038 | [Maximum Number of Operations With the Same Score I](https://leetcode.com/problems/maximum-number-of-operations-with-the-same-score-i/) (`maximum-number-of-operations-with-the-same-score-i`) | Easy |
| 475 | [Heaters](https://leetcode.com/problems/heaters/) (`heaters`) | Medium |
| 2132 | [Stamping the Grid](https://leetcode.com/problems/stamping-the-grid/) (`stamping-the-grid`) | Hard |

## Language interfaces and related cards

- All 260 starter submission shells passed checks: 65 Python `ast.parse`, 65 JavaScript `node --check`, 65 Java `javac`, and 65 C++17 shells with WSL `/usr/bin/g++ -fsyntax-only`. Java and C++ checks for TreeNode, ListNode, and CustomFunction supplied local judge-type stubs; the catalog shells keep those externally supplied interfaces as comments. Compilation confirms syntax only.
- Function names, arguments, return types, and special interfaces were cross-checked against a public four-language snippet index and established catalog conventions. The public description pages did not expose the interactive editor panes, so **exact official editor snippet equivalence remains unconfirmed for all 260 shells**. Phase 2 should resolve any suspected substantive mismatch before approval.
- 61 preliminary related cards were added as factual metadata, with four problems intentionally left without a weak recommendation. 11 cards point outside the supported catalog; they open official problem URLs by slug. Luna's prompt does not include related cards, so this deterministic metadata amendment required no new model calls. The original assembled drafts and attempt checkpoints were preserved in `.original_assembled/`; `related_amendments.json` records old and new input fingerprints. Phase 2 must review the card choices and difficulty grouping.

## Luna generation and usage

The unchanged Editorial Generator used the locally ChatGPT-authenticated Codex CLI with `gpt-6-luna` and `high` reasoning. There was no provider fallback, Groq call, or standalone API-key call. Checkpoints retain per-attempt status, usage, and original input fingerprint. The generated editorial remains `provenance.reviewed: false` and cannot pass the approval gate without a later explicit promotion.

| Metric | 810 Luna | 745 Luna | 680 Sol |
| --- | ---: | ---: | ---: |
| Problems | 65 | 65 | 65 |
| Generation attempts | 65 | 65 | 65 |
| Successful generated calls | 65 | 65 | 65 |
| Failed calls / unknown usage | 0 / 0 | 0 / 0 | 0 / 0 |
| Input tokens | 915,063 | 913,811 | 1,111,280 |
| Cached input tokens (included above) | 559,744 | 470,656 | 894,720 |
| Output tokens | 46,657 | 35,442 | 31,633 |
| Reasoning output tokens (included above) | 24,698 | 15,810 | 4,507 |
| Input tokens per successful problem | 14,077.9 | 14,058.6 | 17,096.6 |
| Output tokens per successful problem | 717.8 | 545.3 | 486.7 |

Cached input is a subset of input, and reasoning output is a subset of output; neither was added twice. Token counts are recorded usage, not billing or cost savings. This draw has many more Hard problems than the 745 batch, so token totals are not a controlled model comparison.

## Deterministic checks

- Facts loader: **65/65 PASS**. Draft importer structural validator: **65/65 PASS**. Exact preserved factual spec fields and related cards: **65/65 PASS**. Distinct slug and LeetCode number from baseline and within draw: **65/65 PASS**. Exactly one primary approach and four language contexts per draft: **65/65 PASS**. Checkpoint draft fingerprint and generated-attempt status: **65/65 PASS**.
- The 69 generated approaches have structural Thinking Steps and Recognition Signals. Structural checks do not establish algorithm correctness or teaching quality.
- Shell syntax/compile: **260/260 PASS** as above. Focused Editorial Generator and Catalog Importer regressions: **14 passed** (94.66 seconds). `git diff --check`: PASS (no tracked edits); a separate trailing-whitespace scan passed for all 66 new factual/report files.
- Original 745-problem catalog and production SQLite: **unchanged**. Approval promotion, production import, live Groq, Policy 9 Full Solution execution, and independent Sol editorial review: **NOT RUN** in Phase 1.

## Phase 2 review requirements and limitations

1. Independently assess every Luna approach for correctness at maximum constraints, complexity, and teaching quality; check Thinking Steps and Recognition Signals. These drafts have only structural validation.
2. Resolve any suspected entry-point mismatch using the official interactive editor or other reliable references. The public description text alone does not prove exact editor signatures.
3. Review the preliminary related cards, especially links outside the supported catalog and cross-difficulty groupings. Empty groups are intentional where no meaningful card was selected.
4. The existing generator stores assembled draft JSON and usage checkpoints but discards transient Codex event streams and original response bytes. Normalized structured editorial payloads can be reconstructed and were verified to reassemble the saved drafts exactly; they are not byte-for-byte original Codex responses.

## Files and resume

- Factual inputs: `backend/catalog/facts_810/*.json` (65 new uncommitted files).
- Assembled Luna drafts: `backend/catalog/drafts/pilot_810/*.json` (65, ignored by Git). Original pre-related copies: `.original_assembled/`; normalized editorial payloads: `.editorial_payloads/`.
- Attempt usage/fingerprints: `backend/catalog/drafts/pilot_810/.checkpoints/*.json`; batch summary `report.md`; selection manifest, eligible pool, related-card index, and amendment log in the same ignored pilot directory.
- Resume/skip check (no generation for completed fingerprints): from `backend/`, set `LEETCOACH_EDITORIAL_MODEL=gpt-6-luna` and `LEETCOACH_EDITORIAL_EFFORT=high`, then run `py -B -m app.editorial_generator --input-dir catalog/facts_810 --output-dir catalog/drafts/pilot_810`. Use `--slug SLUG` only for a failed or missing draft; never delete completed checkpoints to restart the batch.
