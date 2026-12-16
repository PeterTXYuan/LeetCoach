# LeetCoach 940→1005 catalog pilot: Phase 1 Luna generation

Date: 2026-12-15 (America/Los_Angeles)

## Status and scope

**READY FOR INDEPENDENT SOL REVIEW — 1005 BATCH.** The final draw has 65 source-checked factual inputs and 65 structurally valid, unapproved Luna drafts. Editorial correctness, production import, and final approval belong to Phase 2.

- Baseline: 900 approved JSON records and 40 legacy seed problems = 940 real catalog problems, 3,760 real language templates, and 1,330 real approaches. The local SQLite database also has two synthetic problems and remains unchanged. No existing approved catalog content was modified.
- Selection: two incomplete public candidate lists were intersected with the existing 940 slugs excluded, leaving **1,648 eligible slugs**. Python `Random(9401005).shuffle(sorted(slugs))` supplied the draw. One selected page, #2245, could not be checked on an official page through the available source tool; the next shuffled candidate, #1685, replaced it. The original fact, draft, and checkpoint are preserved locally. Sampling is not uniform over all LeetCode problems. Source URLs, SHA-256 fingerprints, order, and replacement are in `catalog/drafts/pilot_1005/selection_manifest.json`.
- Difficulty: **13 Easy, 29 Medium, 23 Hard**. The 65 facts contain **157 examples, 223 constraint entries, 260 four-language shells, and 36 curated related cards**. There are 71 generated canonical approach proposals. Frequently overlapping candidate topics: Array 44, Math 20, Hash Table 17, String 15, Binary Search 11, Sorting 11, Greedy 8, Dynamic Programming 8, Heap (Priority Queue) 8, Counting 8.

## Selected facts and drafts

| # | Problem and official URL | Difficulty | Draft approaches | Calls | Input / cached / output tokens |
| ---: | --- | --- | ---: | ---: | ---: |
| 3407 | [Substring Matching Pattern](https://leetcode.com/problems/substring-matching-pattern/) (`substring-matching-pattern`) | Easy | 1 | 1 | 13,845 / 12,544 / 801 |
| 335 | [Self Crossing](https://leetcode.com/problems/self-crossing/) (`self-crossing`) | Hard | 1 | 1 | 13,839 / 12,544 / 819 |
| 2064 | [Minimized Maximum of Products Distributed to Any Store](https://leetcode.com/problems/minimized-maximum-of-products-distributed-to-any-store/) (`minimized-maximum-of-products-distributed-to-any-store`) | Medium | 1 | 1 | 13,856 / 12,544 / 542 |
| 1494 | [Parallel Courses II](https://leetcode.com/problems/parallel-courses-ii/) (`parallel-courses-ii`) | Hard | 1 | 1 | 13,906 / 12,544 / 835 |
| 2596 | [Check Knight Tour Configuration](https://leetcode.com/problems/check-knight-tour-configuration/) (`check-knight-tour-configuration`) | Medium | 1 | 1 | 13,887 / 0 / 600 |
| 3304 | [Find the K-th Character in String Game I](https://leetcode.com/problems/find-the-k-th-character-in-string-game-i/) (`find-the-k-th-character-in-string-game-i`) | Easy | 1 | 1 | 13,797 / 0 / 561 |
| 1801 | [Number of Orders in the Backlog](https://leetcode.com/problems/number-of-orders-in-the-backlog/) (`number-of-orders-in-the-backlog`) | Medium | 1 | 1 | 13,360 / 9,984 / 554 |
| 1255 | [Maximum Score Words Formed by Letters](https://leetcode.com/problems/maximum-score-words-formed-by-letters/) (`maximum-score-words-formed-by-letters`) | Hard | 1 | 1 | 14,112 / 0 / 711 |
| 1006 | [Clumsy Factorial](https://leetcode.com/problems/clumsy-factorial/) (`clumsy-factorial`) | Medium | 1 | 1 | 13,795 / 0 / 525 |
| 710 | [Random Pick with Blacklist](https://leetcode.com/problems/random-pick-with-blacklist/) (`random-pick-with-blacklist`) | Hard | 1 | 1 | 13,911 / 12,544 / 801 |
| 3426 | [Manhattan Distances of All Arrangements of Pieces](https://leetcode.com/problems/manhattan-distances-of-all-arrangements-of-pieces/) (`manhattan-distances-of-all-arrangements-of-pieces`) | Hard | 1 | 1 | 13,847 / 0 / 774 |
| 2956 | [Find Common Elements Between Two Arrays](https://leetcode.com/problems/find-common-elements-between-two-arrays/) (`find-common-elements-between-two-arrays`) | Easy | 2 | 1 | 13,899 / 12,544 / 711 |
| 1782 | [Count Pairs Of Nodes](https://leetcode.com/problems/count-pairs-of-nodes/) (`count-pairs-of-nodes`) | Hard | 1 | 1 | 13,936 / 0 / 755 |
| 3241 | [Time Taken to Mark All Nodes](https://leetcode.com/problems/time-taken-to-mark-all-nodes/) (`time-taken-to-mark-all-nodes`) | Hard | 1 | 1 | 13,914 / 0 / 1,030 |
| 2182 | [Construct String With Repeat Limit](https://leetcode.com/problems/construct-string-with-repeat-limit/) (`construct-string-with-repeat-limit`) | Medium | 1 | 1 | 13,821 / 0 / 733 |
| 3331 | [Find Subtree Sizes After Changes](https://leetcode.com/problems/find-subtree-sizes-after-changes/) (`find-subtree-sizes-after-changes`) | Medium | 1 | 1 | 13,903 / 12,544 / 645 |
| 3138 | [Minimum Length of Anagram Concatenation](https://leetcode.com/problems/minimum-length-of-anagram-concatenation/) (`minimum-length-of-anagram-concatenation`) | Medium | 1 | 1 | 13,821 / 0 / 689 |
| 2447 | [Number of Subarrays With GCD Equal to K](https://leetcode.com/problems/number-of-subarrays-with-gcd-equal-to-k/) (`number-of-subarrays-with-gcd-equal-to-k`) | Medium | 1 | 1 | 13,807 / 12,544 / 531 |
| 1685 | [Sum of Absolute Differences in a Sorted Array](https://leetcode.com/problems/sum-of-absolute-differences-in-a-sorted-array/) (`sum-of-absolute-differences-in-a-sorted-array`) | Medium | 1 | 1 | 13,845 / 12,544 / 578 |
| 947 | [Most Stones Removed with Same Row or Column](https://leetcode.com/problems/most-stones-removed-with-same-row-or-column/) (`most-stones-removed-with-same-row-or-column`) | Medium | 1 | 1 | 13,870 / 0 / 647 |
| 3049 | [Earliest Second to Mark Indices II](https://leetcode.com/problems/earliest-second-to-mark-indices-ii/) (`earliest-second-to-mark-indices-ii`) | Hard | 1 | 1 | 13,933 / 0 / 1,754 |
| 3404 | [Count Special Subsequences](https://leetcode.com/problems/count-special-subsequences/) (`count-special-subsequences`) | Medium | 1 | 1 | 13,840 / 0 / 1,831 |
| 1185 | [Day of the Week](https://leetcode.com/problems/day-of-the-week/) (`day-of-the-week`) | Easy | 1 | 1 | 13,841 / 0 / 763 |
| 2398 | [Maximum Number of Robots Within Budget](https://leetcode.com/problems/maximum-number-of-robots-within-budget/) (`maximum-number-of-robots-within-budget`) | Hard | 1 | 1 | 13,874 / 12,544 / 639 |
| 3092 | [Most Frequent IDs](https://leetcode.com/problems/most-frequent-ids/) (`most-frequent-ids`) | Medium | 1 | 1 | 13,886 / 12,544 / 638 |
| 1292 | [Maximum Side Length of a Square with Sum Less than or Equal to Threshold](https://leetcode.com/problems/maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold/) (`maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold`) | Medium | 1 | 1 | 13,925 / 12,544 / 667 |
| 1464 | [Maximum Product of Two Elements in an Array](https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/) (`maximum-product-of-two-elements-in-an-array`) | Easy | 1 | 1 | 13,818 / 0 / 488 |
| 2225 | [Find Players With Zero or One Losses](https://leetcode.com/problems/find-players-with-zero-or-one-losses/) (`find-players-with-zero-or-one-losses`) | Medium | 1 | 1 | 13,904 / 0 / 647 |
| 995 | [Minimum Number of K Consecutive Bit Flips](https://leetcode.com/problems/minimum-number-of-k-consecutive-bit-flips/) (`minimum-number-of-k-consecutive-bit-flips`) | Hard | 1 | 1 | 13,851 / 12,544 / 489 |
| 3395 | [Subsequences with a Unique Middle Mode I](https://leetcode.com/problems/subsequences-with-a-unique-middle-mode-i/) (`subsequences-with-a-unique-middle-mode-i`) | Hard | 1 | 1 | 13,869 / 12,544 / 1,577 |
| 2421 | [Number of Good Paths](https://leetcode.com/problems/number-of-good-paths/) (`number-of-good-paths`) | Hard | 1 | 1 | 13,912 / 0 / 700 |
| 922 | [Sort Array By Parity II](https://leetcode.com/problems/sort-array-by-parity-ii/) (`sort-array-by-parity-ii`) | Easy | 2 | 1 | 13,871 / 12,544 / 798 |
| 2222 | [Number of Ways to Select Buildings](https://leetcode.com/problems/number-of-ways-to-select-buildings/) (`number-of-ways-to-select-buildings`) | Medium | 2 | 1 | 13,801 / 12,544 / 836 |
| 405 | [Convert a Number to Hexadecimal](https://leetcode.com/problems/convert-a-number-to-hexadecimal/) (`convert-a-number-to-hexadecimal`) | Easy | 1 | 1 | 13,804 / 0 / 465 |
| 2733 | [Neither Minimum nor Maximum](https://leetcode.com/problems/neither-minimum-nor-maximum/) (`neither-minimum-nor-maximum`) | Easy | 1 | 1 | 13,827 / 12,544 / 540 |
| 3211 | [Generate Binary Strings Without Adjacent Zeros](https://leetcode.com/problems/generate-binary-strings-without-adjacent-zeros/) (`generate-binary-strings-without-adjacent-zeros`) | Medium | 1 | 1 | 13,792 / 12,544 / 509 |
| 1095 | [Find in Mountain Array](https://leetcode.com/problems/find-in-mountain-array/) (`find-in-mountain-array`) | Hard | 1 | 1 | 13,855 / 0 / 518 |
| 1847 | [Closest Room](https://leetcode.com/problems/closest-room/) (`closest-room`) | Hard | 1 | 1 | 13,910 / 0 / 822 |
| 2807 | [Insert Greatest Common Divisors in Linked List](https://leetcode.com/problems/insert-greatest-common-divisors-in-linked-list/) (`insert-greatest-common-divisors-in-linked-list`) | Medium | 1 | 1 | 13,832 / 12,544 / 520 |
| 1991 | [Find the Middle Index in Array](https://leetcode.com/problems/find-the-middle-index-in-array/) (`find-the-middle-index-in-array`) | Easy | 1 | 1 | 13,834 / 0 / 480 |
| 2454 | [Next Greater Element IV](https://leetcode.com/problems/next-greater-element-iv/) (`next-greater-element-iv`) | Hard | 1 | 1 | 13,829 / 12,544 / 602 |
| 1131 | [Maximum of Absolute Value Expression](https://leetcode.com/problems/maximum-of-absolute-value-expression/) (`maximum-of-absolute-value-expression`) | Medium | 1 | 1 | 13,850 / 0 / 554 |
| 1605 | [Find Valid Matrix Given Row and Column Sums](https://leetcode.com/problems/find-valid-matrix-given-row-and-column-sums/) (`find-valid-matrix-given-row-and-column-sums`) | Medium | 1 | 1 | 13,872 / 12,544 / 503 |
| 3303 | [Find the Occurrence of First Almost Equal Substring](https://leetcode.com/problems/find-the-occurrence-of-first-almost-equal-substring/) (`find-the-occurrence-of-first-almost-equal-substring`) | Hard | 1 | 1 | 13,870 / 12,544 / 571 |
| 924 | [Minimize Malware Spread](https://leetcode.com/problems/minimize-malware-spread/) (`minimize-malware-spread`) | Hard | 1 | 1 | 13,962 / 12,544 / 725 |
| 2771 | [Longest Non-decreasing Subarray From Two Arrays](https://leetcode.com/problems/longest-non-decreasing-subarray-from-two-arrays/) (`longest-non-decreasing-subarray-from-two-arrays`) | Medium | 1 | 1 | 13,884 / 0 / 581 |
| 2170 | [Minimum Operations to Make the Array Alternating](https://leetcode.com/problems/minimum-operations-to-make-the-array-alternating/) (`minimum-operations-to-make-the-array-alternating`) | Medium | 1 | 1 | 13,278 / 0 / 662 |
| 1850 | [Minimum Adjacent Swaps to Reach the Kth Smallest Number](https://leetcode.com/problems/minimum-adjacent-swaps-to-reach-the-kth-smallest-number/) (`minimum-adjacent-swaps-to-reach-the-kth-smallest-number`) | Medium | 1 | 1 | 13,847 / 12,544 / 694 |
| 1012 | [Numbers With Repeated Digits](https://leetcode.com/problems/numbers-with-repeated-digits/) (`numbers-with-repeated-digits`) | Hard | 1 | 1 | 13,787 / 12,544 / 550 |
| 923 | [3Sum With Multiplicity](https://leetcode.com/problems/3sum-with-multiplicity/) (`3sum-with-multiplicity`) | Medium | 2 | 1 | 13,870 / 0 / 790 |
| 3403 | [Find the Lexicographically Largest String From the Box I](https://leetcode.com/problems/find-the-lexicographically-largest-string-from-the-box-i/) (`find-the-lexicographically-largest-string-from-the-box-i`) | Medium | 1 | 1 | 13,835 / 0 / 794 |
| 835 | [Image Overlap](https://leetcode.com/problems/image-overlap/) (`image-overlap`) | Medium | 2 | 1 | 13,901 / 0 / 821 |
| 2259 | [Remove Digit From Number to Maximize Result](https://leetcode.com/problems/remove-digit-from-number-to-maximize-result/) (`remove-digit-from-number-to-maximize-result`) | Easy | 1 | 1 | 13,860 / 12,544 / 566 |
| 1512 | [Number of Good Pairs](https://leetcode.com/problems/number-of-good-pairs/) (`number-of-good-pairs`) | Easy | 1 | 1 | 13,819 / 12,544 / 544 |
| 2974 | [Minimum Number Game](https://leetcode.com/problems/minimum-number-game/) (`minimum-number-game`) | Easy | 1 | 1 | 13,839 / 0 / 748 |
| 883 | [Projection Area of 3D Shapes](https://leetcode.com/problems/projection-area-of-3d-shapes/) (`projection-area-of-3d-shapes`) | Easy | 1 | 1 | 13,833 / 12,544 / 478 |
| 2065 | [Maximum Path Quality of a Graph](https://leetcode.com/problems/maximum-path-quality-of-a-graph/) (`maximum-path-quality-of-a-graph`) | Hard | 1 | 1 | 14,006 / 0 / 1,097 |
| 1830 | [Minimum Number of Operations to Make String Sorted](https://leetcode.com/problems/minimum-number-of-operations-to-make-string-sorted/) (`minimum-number-of-operations-to-make-string-sorted`) | Hard | 1 | 1 | 13,817 / 12,544 / 816 |
| 1157 | [Online Majority Element In Subarray](https://leetcode.com/problems/online-majority-element-in-subarray/) (`online-majority-element-in-subarray`) | Hard | 1 | 1 | 13,905 / 12,544 / 704 |
| 1019 | [Next Greater Node In Linked List](https://leetcode.com/problems/next-greater-node-in-linked-list/) (`next-greater-node-in-linked-list`) | Medium | 2 | 1 | 13,836 / 12,544 / 734 |
| 1330 | [Reverse Subarray To Maximize Array Value](https://leetcode.com/problems/reverse-subarray-to-maximize-array-value/) (`reverse-subarray-to-maximize-array-value`) | Hard | 1 | 1 | 13,280 / 9,984 / 821 |
| 3292 | [Minimum Number of Valid Strings to Form Target II](https://leetcode.com/problems/minimum-number-of-valid-strings-to-form-target-ii/) (`minimum-number-of-valid-strings-to-form-target-ii`) | Hard | 1 | 1 | 13,908 / 12,544 / 1,415 |
| 3084 | [Count Substrings Starting and Ending with Given Character](https://leetcode.com/problems/count-substrings-starting-and-ending-with-given-character/) (`count-substrings-starting-and-ending-with-given-character`) | Medium | 1 | 1 | 13,806 / 0 / 481 |
| 2521 | [Distinct Prime Factors of Product of Array](https://leetcode.com/problems/distinct-prime-factors-of-product-of-array/) (`distinct-prime-factors-of-product-of-array`) | Medium | 1 | 1 | 13,801 / 12,544 / 549 |
| 3040 | [Maximum Number of Operations With the Same Score II](https://leetcode.com/problems/maximum-number-of-operations-with-the-same-score-ii/) (`maximum-number-of-operations-with-the-same-score-ii`) | Medium | 1 | 1 | 13,828 / 0 / 645 |

## Recorded generator usage

The unchanged Editorial Generator used the ChatGPT-authenticated Codex CLI with **`gpt-6-luna` and High reasoning** in four disjoint partitions. It made no Groq or standalone API-key calls, and no model fallback. The 65 selected drafts all succeeded on their first call. The rejected but successfully generated #2245 draft adds one historical call; it is excluded from the final 65. No timeout, cancellation, retry, or unknown-usage attempt was recorded.

| Measure | Selected 65 | All 66 calls including archived replacement | Prior 940 Luna | 875 Luna | 810 Luna | 745 Luna | 680 Sol |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Input tokens | 899,473 | 913,377 | 913,167 | 915,242 | 915,063 | 913,811 | 1,111,280 |
| Cached input, included above | 433,920 | 446,464 | 486,912 | 445,056 | 559,744 | 470,656 | 894,720 |
| Output tokens | 46,968 | 47,880 | 43,833 | 53,527 | 46,657 | 35,442 | 31,633 |
| Reasoning output, included above | 23,843 | 24,326 | 21,925 | 30,107 | 24,698 | 15,810 | 4,507 |

Selected calls averaged **14,561 recorded input-plus-output tokens per problem**; cached input and reasoning output are included in those totals, not added again. Recorded usage is neither a cost estimate nor actual billing. Different draws and the replacement make the historical comparison observational, not a controlled model-quality comparison. Review-session token usage is unavailable.

| Difficulty | Problems | Calls | Input | Cached input | Output | Reasoning output |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Easy | 13 | 13 | 179,887 | 87,808 | 7,943 | 3,586 |
| Medium | 29 | 29 | 400,553 | 173,056 | 19,500 | 9,372 |
| Hard | 23 | 23 | 319,033 | 173,056 | 19,525 | 10,885 |

## Factual and deterministic validation

- Factual inputs use original approach-neutral restatements, official problem URLs, factual example inputs/outputs and constraints, and four-language submission contracts. Public candidate metadata was a transcription aid; it is not treated as a redistribution license. The final #1685 replacement was checked against its accessible official problem page. Direct official editor snippets were unavailable for some languages, so byte-for-byte editor parity is unverified.
- A source reconciliation added the official class-operation examples for Random Pick with Blacklist and Online Majority Element in Subarray; the corresponding shells preserve their constructor and multi-method contracts. The optional in-place follow-up for Sort Array By Parity II was labeled optional. Five other task-rule/reference-date clarifications and 35 manually selected related cards were added as metadata. The original assembled Luna drafts, fact files, and checkpoints before these amendments are archived under `catalog/drafts/pilot_1005/.before_phase1_metadata_amendments/`; the #2245 replacement artifacts are under `.replaced_candidate_2245/`. `phase1_metadata_amendments.json` records historical and current fingerprints. A field comparison confirmed the generated approaches, descriptions, and summaries of all 64 retained drafts were unchanged by the metadata amendment; #1685 was generated after the replacement.
- Fact loader, 65 distinct new slugs and numbers, structural draft/importer validation, exact factual field parity, exactly one primary approach per draft, four-language context presence, and checkpoint fingerprint consistency: **65/65 PASS** (`py -B -m catalog.drafts.pilot_1005.verify_phase1`). The resume check generated zero, skipped 65, found zero stale and zero failed drafts.
- Submission shells: **65 Python AST parses, 65 JavaScript `node --check`, 65 Java `javac`, and 65 C++17 WSL `g++ -fsyntax-only` checks**. The temporary checker supplied the judge-owned MountainArray interface for syntax checks; this does not imply its runtime behavior was tested.
- The Catalog Importer refused the draft directory because every generated record remains `provenance.reviewed: false`; this confirms the manual approval gate. A read-only check of `backend/leetcoach.db` found 942 physical problems, 3,768 templates, and 1,332 approaches, with `PRAGMA integrity_check=ok` and no foreign-key errors. No main database import, live Groq call, or generated Full Solution execution occurred. Shell compilation and structural validation do not establish algorithm correctness.

## Phase 2 independent review handoff

- Review **all 65** generated approaches, summaries, complexity claims, thinking steps, recognition signals, related cards, originality, and factual completeness before approving. Risk flags prioritize review; they do not constitute an editorial decision.
- **State-heavy DP and counting:** Parallel Courses II, Manhattan Distances of All Arrangements of Pieces, Count Pairs of Nodes, Earliest Second to Mark Indices II, Subsequences with a Unique Middle Mode I, Numbers With Repeated Digits, Minimum Number of Operations to Make String Sorted, and Minimum Number of Valid Strings to Form Target II. Confirm constraints, modulo arithmetic, and JavaScript precision.
- **Graph, tree, and greedy invariants:** Time Taken to Mark All Nodes, Number of Good Paths, Minimize Malware Spread, Maximum Path Quality of a Graph, Most Stones Removed with Same Row or Column, Construct String With Repeat Limit, and Closest Room. Check duplicate-edge treatment, rerooting transitions, and recursion depth.
- **Interactive/class contracts and probabilistic behavior:** Random Pick with Blacklist, Find in Mountain Array, and Online Majority Element in Subarray. Check uniform sampling, the 100-call limit, constructor/method signatures, and threshold verification.
- **Other edge cases:** Self Crossing endpoint contact; Maximum Number of Robots Within Budget overflow; Minimum Number of K Consecutive Bit Flips impossible suffixes; Next Greater Element IV strictly greater order; Reverse Subarray to Maximize Array Value endpoint reversals; Image Overlap no rotation; Find the Occurrence of First Almost Equal Substring optional follow-up only.
- Exact interactive LeetCode editor-stub parity remains unverified where the public description did not expose stubs. Source permission is limited to original restatement and factual inputs/outputs; no LeetCode prose redistribution license is claimed. The generator stores assembled draft JSON and per-call usage checkpoints, not transient raw Codex event bytes.

## Local artifacts and next phase

- Factual records: `backend/catalog/facts_1005/*.json` (65).
- Unapproved assembled Luna drafts: `backend/catalog/drafts/pilot_1005/editorials/*.json` (65, ignored).
- Per-attempt usage and fingerprints: `backend/catalog/drafts/pilot_1005/editorials/.checkpoints/*.json` (65, ignored); aggregate `report.md` in the same folder.
- Selection manifest, source snapshots, amendments, archived originals/replacement, and one-use verification helpers: `backend/catalog/drafts/pilot_1005/` (ignored).
- Phase 2 should independently review and correct staged copies, then back up and import the approved catalog only after its own validation gates. No production catalog or database change is authorized by this Phase 1 report.
