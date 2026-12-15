# LeetCoach 875→940: Phase 1 Luna generation

Date: 2026-12-13 (America/Los_Angeles)

## Status and scope

**READY FOR INDEPENDENT SOL REVIEW — 940 BATCH.** All 65 factual inputs and 65 unapproved Luna drafts exist and pass the Phase 1 deterministic gates. This is neither editorial acceptance nor production import.

- Baseline: 835 approved JSON records plus 40 legacy seed problems = 875 real problems, 3,500 real-problem language templates, and 1,263 canonical approaches. The local database has two additional synthetic rows. No approved catalog record or main database was modified.
- Reproducible selection: seed `875940`, 1,713 eligible slugs after excluding the existing 875. It randomly samples without replacement from the intersection of two incomplete public candidate lists. This is not uniform sampling of all LeetCode problems. Source URLs, SHA-256 fingerprints, and the selected draw order are in the selection manifest. No difficulty quota was imposed.
- Factual inputs use original task restatements and factual example inputs/outputs, plus candidate metadata as a transcription aid. Official public page search results were available for 62 problems; Minimum Operations to Make Binary Array Elements Equal to One II, Cat and Mouse II, and Report Spam Message were cross-checked on their official `leetcode.cn` pages. The English Report Spam Message page was not retrievable, so the factual provenance points to the accessible official Chinese page. Exact interactive editor snippet equivalence was not independently established for every language.
- Draw: **21 Easy / 28 Medium / 16 Hard**. Facts contain **155 examples**, **217 constraint entries**, **260 submission shells**, and **48 preliminary related cards**. The most frequent overlapping source topics are: Array 34, String 23, Dynamic Programming 16, Math 15, Hash Table 15, Matrix 9, Greedy 7, Sorting 7, Prefix Sum 5, Heap (Priority Queue) 5, Graph 5, Bit Manipulation 5.

## Selected problems and generated drafts

| # | Problem and source | Difficulty | Approaches | Attempts | Input / cached / output tokens |
| ---: | --- | --- | ---: | ---: | ---: |
| 2652 | [Sum Multiples](https://leetcode.com/problems/sum-multiples/) (`sum-multiples`) | Easy | 1 | 1 | 13,484 / 9,856 / 417 |
| 3316 | [Find Maximum Removals From Source String](https://leetcode.com/problems/find-maximum-removals-from-source-string/) (`find-maximum-removals-from-source-string`) | Medium | 1 | 1 | 14,218 / 0 / 813 |
| 2848 | [Points That Intersect With Cars](https://leetcode.com/problems/points-that-intersect-with-cars/) (`points-that-intersect-with-cars`) | Easy | 1 | 1 | 14,051 / 0 / 597 |
| 3351 | [Sum of Good Subsequences](https://leetcode.com/problems/sum-of-good-subsequences/) (`sum-of-good-subsequences`) | Hard | 1 | 1 | 14,056 / 0 / 613 |
| 2586 | [Count the Number of Vowel Strings in Range](https://leetcode.com/problems/count-the-number-of-vowel-strings-in-range/) (`count-the-number-of-vowel-strings-in-range`) | Easy | 1 | 1 | 14,091 / 12,800 / 525 |
| 2338 | [Count the Number of Ideal Arrays](https://leetcode.com/problems/count-the-number-of-ideal-arrays/) (`count-the-number-of-ideal-arrays`) | Hard | 1 | 1 | 14,048 / 12,800 / 1,031 |
| 3405 | [Count the Number of Arrays with K Matching Adjacent Elements](https://leetcode.com/problems/count-the-number-of-arrays-with-k-matching-adjacent-elements/) (`count-the-number-of-arrays-with-k-matching-adjacent-elements`) | Hard | 1 | 1 | 14,085 / 0 / 657 |
| 667 | [Beautiful Arrangement II](https://leetcode.com/problems/beautiful-arrangement-ii/) (`beautiful-arrangement-ii`) | Medium | 1 | 1 | 13,472 / 0 / 1,081 |
| 2233 | [Maximum Product After K Increments](https://leetcode.com/problems/maximum-product-after-k-increments/) (`maximum-product-after-k-increments`) | Medium | 1 | 1 | 14,055 / 12,800 / 700 |
| 1288 | [Remove Covered Intervals](https://leetcode.com/problems/remove-covered-intervals/) (`remove-covered-intervals`) | Medium | 1 | 1 | 14,066 / 12,800 / 653 |
| 2719 | [Count of Integers](https://leetcode.com/problems/count-of-integers/) (`count-of-integers`) | Hard | 1 | 1 | 14,082 / 0 / 778 |
| 2592 | [Maximize Greatness of an Array](https://leetcode.com/problems/maximize-greatness-of-an-array/) (`maximize-greatness-of-an-array`) | Medium | 1 | 1 | 14,049 / 12,800 / 565 |
| 777 | [Swap Adjacent in LR String](https://leetcode.com/problems/swap-adjacent-in-lr-string/) (`swap-adjacent-in-lr-string`) | Medium | 1 | 1 | 14,065 / 12,800 / 515 |
| 513 | [Find Bottom Left Tree Value](https://leetcode.com/problems/find-bottom-left-tree-value/) (`find-bottom-left-tree-value`) | Medium | 2 | 1 | 14,059 / 12,800 / 660 |
| 1896 | [Minimum Cost to Change the Final Value of Expression](https://leetcode.com/problems/minimum-cost-to-change-the-final-value-of-expression/) (`minimum-cost-to-change-the-final-value-of-expression`) | Hard | 1 | 1 | 14,140 / 12,800 / 843 |
| 2942 | [Find Words Containing Character](https://leetcode.com/problems/find-words-containing-character/) (`find-words-containing-character`) | Easy | 1 | 1 | 14,101 / 12,800 / 387 |
| 2876 | [Count Visited Nodes in a Directed Graph](https://leetcode.com/problems/count-visited-nodes-in-a-directed-graph/) (`count-visited-nodes-in-a-directed-graph`) | Hard | 1 | 1 | 14,084 / 12,800 / 593 |
| 2545 | [Sort the Students by Their Kth Score](https://leetcode.com/problems/sort-the-students-by-their-kth-score/) (`sort-the-students-by-their-kth-score`) | Medium | 1 | 1 | 14,127 / 12,800 / 660 |
| 3386 | [Button with Longest Push Time](https://leetcode.com/problems/button-with-longest-push-time/) (`button-with-longest-push-time`) | Easy | 1 | 1 | 14,095 / 0 / 483 |
| 504 | [Base 7](https://leetcode.com/problems/base-7/) (`base-7`) | Easy | 1 | 1 | 14,017 / 0 / 388 |
| 1275 | [Find Winner on a Tic Tac Toe Game](https://leetcode.com/problems/find-winner-on-a-tic-tac-toe-game/) (`find-winner-on-a-tic-tac-toe-game`) | Easy | 1 | 1 | 13,620 / 9,856 / 565 |
| 1496 | [Path Crossing](https://leetcode.com/problems/path-crossing/) (`path-crossing`) | Easy | 1 | 1 | 14,038 / 12,800 / 490 |
| 834 | [Sum of Distances in Tree](https://leetcode.com/problems/sum-of-distances-in-tree/) (`sum-of-distances-in-tree`) | Hard | 1 | 1 | 14,124 / 12,800 / 639 |
| 3190 | [Find Minimum Operations to Make All Elements Divisible by Three](https://leetcode.com/problems/find-minimum-operations-to-make-all-elements-divisible-by-three/) (`find-minimum-operations-to-make-all-elements-divisible-by-three`) | Easy | 1 | 1 | 14,037 / 0 / 499 |
| 2615 | [Sum of Distances](https://leetcode.com/problems/sum-of-distances/) (`sum-of-distances`) | Medium | 1 | 1 | 14,064 / 12,800 / 590 |
| 1738 | [Find Kth Largest XOR Coordinate Value](https://leetcode.com/problems/find-kth-largest-xor-coordinate-value/) (`find-kth-largest-xor-coordinate-value`) | Medium | 1 | 1 | 14,106 / 12,800 / 738 |
| 2457 | [Minimum Addition to Make Integer Beautiful](https://leetcode.com/problems/minimum-addition-to-make-integer-beautiful/) (`minimum-addition-to-make-integer-beautiful`) | Medium | 1 | 1 | 14,081 / 12,800 / 726 |
| 2428 | [Maximum Sum of an Hourglass](https://leetcode.com/problems/maximum-sum-of-an-hourglass/) (`maximum-sum-of-an-hourglass`) | Medium | 1 | 1 | 14,101 / 12,800 / 431 |
| 2493 | [Divide Nodes Into the Maximum Number of Groups](https://leetcode.com/problems/divide-nodes-into-the-maximum-number-of-groups/) (`divide-nodes-into-the-maximum-number-of-groups`) | Hard | 1 | 1 | 14,122 / 9,856 / 910 |
| 2605 | [Form Smallest Number From Two Digit Arrays](https://leetcode.com/problems/form-smallest-number-from-two-digit-arrays/) (`form-smallest-number-from-two-digit-arrays`) | Easy | 1 | 1 | 14,082 / 12,800 / 492 |
| 1694 | [Reformat Phone Number](https://leetcode.com/problems/reformat-phone-number/) (`reformat-phone-number`) | Easy | 1 | 1 | 14,111 / 12,800 / 411 |
| 766 | [Toeplitz Matrix](https://leetcode.com/problems/toeplitz-matrix/) (`toeplitz-matrix`) | Easy | 1 | 1 | 14,063 / 12,800 / 587 |
| 664 | [Strange Printer](https://leetcode.com/problems/strange-printer/) (`strange-printer`) | Hard | 1 | 1 | 14,028 / 12,800 / 441 |
| 2151 | [Maximum Good People Based on Statements](https://leetcode.com/problems/maximum-good-people-based-on-statements/) (`maximum-good-people-based-on-statements`) | Hard | 1 | 1 | 14,100 / 12,800 / 693 |
| 1130 | [Minimum Cost Tree From Leaf Values](https://leetcode.com/problems/minimum-cost-tree-from-leaf-values/) (`minimum-cost-tree-from-leaf-values`) | Medium | 2 | 1 | 14,076 / 12,800 / 839 |
| 2679 | [Sum in a Matrix](https://leetcode.com/problems/sum-in-a-matrix/) (`sum-in-a-matrix`) | Medium | 1 | 1 | 14,064 / 12,800 / 1,010 |
| 2331 | [Evaluate Boolean Binary Tree](https://leetcode.com/problems/evaluate-boolean-binary-tree/) (`evaluate-boolean-binary-tree`) | Easy | 1 | 1 | 14,089 / 0 / 389 |
| 1016 | [Binary String With Substrings Representing 1 To N](https://leetcode.com/problems/binary-string-with-substrings-representing-1-to-n/) (`binary-string-with-substrings-representing-1-to-n`) | Medium | 1 | 1 | 14,056 / 0 / 1,274 |
| 725 | [Split Linked List in Parts](https://leetcode.com/problems/split-linked-list-in-parts/) (`split-linked-list-in-parts`) | Medium | 1 | 1 | 14,117 / 12,800 / 605 |
| 2353 | [Design a Food Rating System](https://leetcode.com/problems/design-a-food-rating-system/) (`design-a-food-rating-system`) | Medium | 2 | 1 | 13,779 / 0 / 1,026 |
| 1043 | [Partition Array for Maximum Sum](https://leetcode.com/problems/partition-array-for-maximum-sum/) (`partition-array-for-maximum-sum`) | Medium | 1 | 1 | 14,093 / 0 / 555 |
| 3192 | [Minimum Operations to Make Binary Array Elements Equal to One II](https://leetcode.com/problems/minimum-operations-to-make-binary-array-elements-equal-to-one-ii/) (`minimum-operations-to-make-binary-array-elements-equal-to-one-ii`) | Medium | 1 | 1 | 14,044 / 12,800 / 415 |
| 566 | [Reshape the Matrix](https://leetcode.com/problems/reshape-the-matrix/) (`reshape-the-matrix`) | Easy | 1 | 1 | 14,098 / 0 / 651 |
| 459 | [Repeated Substring Pattern](https://leetcode.com/problems/repeated-substring-pattern/) (`repeated-substring-pattern`) | Easy | 1 | 1 | 14,027 / 12,800 / 456 |
| 1878 | [Get Biggest Three Rhombus Sums in a Grid](https://leetcode.com/problems/get-biggest-three-rhombus-sums-in-a-grid/) (`get-biggest-three-rhombus-sums-in-a-grid`) | Medium | 1 | 1 | 14,164 / 0 / 1,225 |
| 2815 | [Max Pair Sum in an Array](https://leetcode.com/problems/max-pair-sum-in-an-array/) (`max-pair-sum-in-an-array`) | Easy | 1 | 1 | 14,062 / 12,800 / 510 |
| 2261 | [K Divisible Elements Subarrays](https://leetcode.com/problems/k-divisible-elements-subarrays/) (`k-divisible-elements-subarrays`) | Medium | 1 | 1 | 14,077 / 0 / 565 |
| 1003 | [Check If Word Is Valid After Substitutions](https://leetcode.com/problems/check-if-word-is-valid-after-substitutions/) (`check-if-word-is-valid-after-substitutions`) | Medium | 1 | 1 | 14,062 / 0 / 550 |
| 3295 | [Report Spam Message](https://leetcode.cn/problems/report-spam-message/) (`report-spam-message`) | Medium | 1 | 1 | 14,086 / 12,800 / 634 |
| 1728 | [Cat and Mouse II](https://leetcode.com/problems/cat-and-mouse-ii/) (`cat-and-mouse-ii`) | Hard | 1 | 1 | 14,298 / 0 / 1,516 |
| 843 | [Guess the Word](https://leetcode.com/problems/guess-the-word/) (`guess-the-word`) | Hard | 1 | 1 | 14,136 / 9,856 / 684 |
| 1659 | [Maximize Grid Happiness](https://leetcode.com/problems/maximize-grid-happiness/) (`maximize-grid-happiness`) | Hard | 1 | 1 | 14,146 / 0 / 734 |
| 2513 | [Minimize the Maximum of Two Arrays](https://leetcode.com/problems/minimize-the-maximum-of-two-arrays/) (`minimize-the-maximum-of-two-arrays`) | Medium | 1 | 1 | 14,156 / 12,800 / 935 |
| 1541 | [Minimum Insertions to Balance a Parentheses String](https://leetcode.com/problems/minimum-insertions-to-balance-a-parentheses-string/) (`minimum-insertions-to-balance-a-parentheses-string`) | Medium | 1 | 1 | 14,053 / 12,800 / 534 |
| 1702 | [Maximum Binary String After Change](https://leetcode.com/problems/maximum-binary-string-after-change/) (`maximum-binary-string-after-change`) | Medium | 1 | 1 | 14,047 / 0 / 813 |
| 2996 | [Smallest Missing Integer Greater Than Sequential Prefix Sum](https://leetcode.com/problems/smallest-missing-integer-greater-than-sequential-prefix-sum/) (`smallest-missing-integer-greater-than-sequential-prefix-sum`) | Easy | 1 | 1 | 13,504 / 12,288 / 570 |
| 1455 | [Check If a Word Occurs As a Prefix of Any Word in a Sentence](https://leetcode.com/problems/check-if-a-word-occurs-as-a-prefix-of-any-word-in-a-sentence/) (`check-if-a-word-occurs-as-a-prefix-of-any-word-in-a-sentence`) | Easy | 1 | 1 | 14,093 / 0 / 703 |
| 2056 | [Number of Valid Move Combinations On Chessboard](https://leetcode.com/problems/number-of-valid-move-combinations-on-chessboard/) (`number-of-valid-move-combinations-on-chessboard`) | Hard | 1 | 1 | 14,150 / 12,800 / 859 |
| 2203 | [Minimum Weighted Subgraph With the Required Paths](https://leetcode.com/problems/minimum-weighted-subgraph-with-the-required-paths/) (`minimum-weighted-subgraph-with-the-required-paths`) | Hard | 1 | 1 | 14,204 / 0 / 912 |
| 3007 | [Maximum Number That Sum of the Prices Is Less Than or Equal to K](https://leetcode.com/problems/maximum-number-that-sum-of-the-prices-is-less-than-or-equal-to-k/) (`maximum-number-that-sum-of-the-prices-is-less-than-or-equal-to-k`) | Medium | 1 | 1 | 14,067 / 0 / 854 |
| 2609 | [Find the Longest Balanced Substring of a Binary String](https://leetcode.com/problems/find-the-longest-balanced-substring-of-a-binary-string/) (`find-the-longest-balanced-substring-of-a-binary-string`) | Easy | 1 | 1 | 14,052 / 12,800 / 515 |
| 2525 | [Categorize Box According to Criteria](https://leetcode.com/problems/categorize-box-according-to-criteria/) (`categorize-box-according-to-criteria`) | Easy | 1 | 1 | 14,083 / 0 / 440 |
| 3392 | [Count Subarrays of Length Three With a Condition](https://leetcode.com/problems/count-subarrays-of-length-three-with-a-condition/) (`count-subarrays-of-length-three-with-a-condition`) | Easy | 1 | 1 | 14,031 / 0 / 451 |
| 2266 | [Count Number of Texts](https://leetcode.com/problems/count-number-of-texts/) (`count-number-of-texts`) | Medium | 1 | 1 | 14,072 / 0 / 682 |
| 828 | [Count Unique Characters of All Substrings of a Given String](https://leetcode.com/problems/count-unique-characters-of-all-substrings-of-a-given-string/) (`count-unique-characters-of-all-substrings-of-a-given-string`) | Hard | 1 | 1 | 14,059 / 12,800 / 756 |

## Recorded generator usage

The unchanged Editorial Generator invoked the locally ChatGPT-authenticated Codex CLI with **`gpt-6-luna` / `high`** in three disjoint partitions. It made no Groq or standalone API-key calls and did not use a fallback model. Tokens below are recorded usage, not a cost or billing estimate. Cached input is part of input, and reasoning output is part of output; neither is added twice.

| Metric | 940 Luna | 875 Luna | 810 Luna | 745 Luna | 680 Sol |
| --- | ---: | ---: | ---: | ---: | ---: |
| Problems | 65 | 65 | 65 | 65 | 65 |
| Attempts / generated | 65 / 65 | 65 / 65 | 65 / 65 | 65 / 65 | 65 / 65 |
| First-attempt generated | 65/65 | 65/65 | 65/65 | 65/65 | 65/65 |
| Failed / unknown-usage attempts | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Input tokens | 913,167 | 915,242 | 915,063 | 913,811 | 1,111,280 |
| Cached input tokens | 486,912 | 445,056 | 559,744 | 470,656 | 894,720 |
| Output tokens | 43,833 | 53,527 | 46,657 | 35,442 | 31,633 |
| Reasoning output tokens | 21,925 | 30,107 | 24,698 | 15,810 | 4,507 |
| Mean input / output per problem | 14,048.7 / 674.4 | 14,080.6 / 823.5 | 14,077.9 / 717.8 | 14,058.6 / 545.3 | 17,096.6 / 486.7 |

Previous-run metrics are copied from the earlier pilot reports. Different random draws make this an operational comparison, not a controlled quality or model comparison. The generator does not persist per-call latency; no duration is claimed.

| Difficulty | Problems | Attempts | Input | Cached input | Output | Reasoning output |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Easy | 21 | 21 | 293,829 | 147,200 | 10,526 | 4,240 |
| Medium | 28 | 28 | 393,476 | 217,600 | 20,648 | 10,834 |
| Hard | 16 | 16 | 225,862 | 122,112 | 12,659 | 6,851 |

## Deterministic validation

- Fact loader and reviewed source provenance: **65/65 PASS**. Unique slugs and problem numbers against the baseline and within the draw: **65/65 PASS**. Factual example-count parity with candidate transcription: **65/65 PASS**; Cat and Mouse II's two additional official examples and the FoodRatings class-operation example were checked separately.
- Rebuilding the facts in a temporary directory with the corrected formatter produced **65/65 equivalent JSON records** after parsing, including both post-generation metadata amendments. No live catalog file was rewritten by this check.
- A constraint-transcription audit caught one erroneous exponent expansion: Sort the Students has `1 <= m, n <= 250`, not `2^50`. The fact and assembled draft metadata were corrected; generated summary, description, approaches, and usage were unchanged. Original fact, draft, and checkpoint copies are under `backend/catalog/drafts/pilot_940/.before_constraint_250_fix/`; `constraint_250_amendment.json` records both fingerprints. The recorded generation attempt retains its original input fingerprint, while the checkpoint's current fingerprint matches the corrected fact. Resume still skips all 65 without regeneration.
- Report Spam Message was subsequently checked against its accessible official LeetCode China page. Its two examples, difficulty, task rule, and constraints matched; only provenance source details were changed from the secondary cross-check. Original fact, draft, and checkpoint copies and both fingerprints are preserved under `.before_report_spam_official_source/` and `report_spam_official_source_amendment.json`. No editorial content or recorded usage changed.
- Draft/importer structural validation, exact factual parity, one primary approach, four language contexts, and checkpoint fingerprint consistency: **65/65 PASS**. The drafts contain 68 generated approaches. These checks do not establish algorithmic correctness.
- Submission shells: **65 Python AST**, **65 JavaScript `node --check`**, **65 Java `javac`**, and **65 C++17 WSL `g++ -fsyntax-only`** passed. Judge-provided `Master` was stubbed only for temporary compilation. Shell syntax does not establish exact editor signature equivalence or a working solution.
- Review gate: all 65 drafts remain `provenance.reviewed: false`; `py -B -m app.catalog_import --input-dir catalog/drafts/pilot_940/editorials validate` exited 1 with `base-7: provenance must be explicitly reviewed`, as intended. A checkpointed resume reported **0 generated / 65 skipped / 0 stale / 0 failed**, with no new model calls.
- Focused Editorial Generator and Catalog Importer regressions: **14 passed, 1 dependency deprecation warning** (127.62 seconds). `git diff --check`: PASS. An explicit trailing-whitespace scan covered all 65 untracked factual JSONs and this report: PASS.
- Local database remained at **877 physical problem rows** (875 real plus two synthetic), **3,508 physical templates**, SQLite integrity `ok`, and no foreign-key violations. No production import, live Groq request, or Full Solution correctness execution was performed.

## Phase 2 review and limitations

1. Independently review every generated approach, complexity claim, thinking step, recognition signal, originality, and related card before approval. Structural validation cannot establish mathematical correctness or teaching quality.
2. Give particular attention to high-risk topics: Cat and Mouse II and Guess the Word (game/interactive rules), Number of Valid Move Combinations on Chessboard (simultaneous motion), Maximize Grid Happiness and Count of Ideal Arrays (large-state DP), Count of Integers (digit DP), Strange Printer (interval DP), Minimum Cost Tree From Leaf Values (greedy invariant), Minimum Weighted Subgraph (shortest paths and overflow), and Maximum Number That Sum of Prices Is Less Than or Equal to K (bit counting). Check recursion feasibility and numeric bounds in each language.
3. Confirm any uncertain editor signatures against reliable references. The public problem descriptions and source snippets did not prove byte-for-byte equivalence to current interactive editor stubs. Report Spam Message's official English page was not directly retrievable, but its official Chinese page supplied the factual cross-check. The source metadata has no LeetCode prose redistribution license, and the records claim none.
4. As in prior batches, the generator preserves assembled draft JSON and per-call checkpoint usage but not transient raw Codex event bytes. The untouched assembled drafts are the original stored editorial output for this phase.

## Artifact locations and resume

- Factual inputs: `backend/catalog/facts_940/*.json` (65 uncommitted files).
- Original assembled Luna drafts: `backend/catalog/drafts/pilot_940/editorials/*.json` (ignored, 65).
- Attempt checkpoints, statuses, and input fingerprints: `backend/catalog/drafts/pilot_940/editorials/.checkpoints/*.json`; generator summary: `backend/catalog/drafts/pilot_940/editorials/report.md`.
- Reproducible selection, public candidate source snapshots, one-use factual/shell verification helpers: `backend/catalog/drafts/pilot_940/` (ignored).
- The two post-generation fact/provenance amendments and original pre-correction copies are documented in `backend/catalog/drafts/pilot_940/constraint_250_amendment.json`, `report_spam_official_source_amendment.json`, `.before_constraint_250_fix/`, and `.before_report_spam_official_source/` (ignored).
- To verify without generation, run `py -B -m catalog.drafts.pilot_940.verify_phase1` from `backend/`. With `LEETCOACH_EDITORIAL_MODEL=gpt-6-luna` and `LEETCOACH_EDITORIAL_EFFORT=high`, the normal `py -B -m app.editorial_generator --input-dir catalog/facts_940 --output-dir catalog/drafts/pilot_940/editorials` skips completed matching checkpoints; target only a missing or genuinely failed slug with `--slug`.
