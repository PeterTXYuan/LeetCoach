# Catalog Importer / Editorial Generator 60-to-110 pilot

This is the historical preapproval pilot report. The project owner subsequently approved all 50 records; see `catalog_110_finalization_report.md` for the reviewed import and current catalog state.

## Scope and review gate

Selected 50 distinct problems from individually opened official LeetCode problem pages. Facts were manually transcribed into original task restatements and factual input/output examples; the submission contracts were reconstructed from the documented entry points. No automated page collection, unauthorized GraphQL, Groq call, main SQLite import, or public publication occurred. All 50 staged editorial records remain `provenance.reviewed: false` pending project-owner approval. No LeetCode redistribution license is claimed.

The 50 comprise **10 Easy, 30 Medium, and 10 Hard** problems across arrays and hashing, sliding windows, stacks, binary search, linked lists, trees, graphs, backtracking, dynamic programming, and intervals/heaps. None overlaps the existing 60 slugs.

| Pattern area | Problems |
| --- | ---: |
| Arrays and hashing | 7 |
| Sliding windows and two pointers | 6 |
| Stacks | 4 |
| Binary search | 4 |
| Linked lists | 4 |
| Trees | 7 |
| Graphs and grids | 5 |
| Backtracking | 4 |
| Dynamic programming and greedy choices | 7 |
| Intervals and heaps | 2 |

## Generation and coverage

- Authenticated local `codex exec` with ChatGPT; model `gpt-5.6-sol`, Medium reasoning. The existing Editorial Generator made one structured-output call per selected problem and retained a per-problem checkpoint and raw draft.
- First-pass success **47/50**. Three calls timed out without a returned usage record; targeted retries generated all three. A final example correction triggered one additional generation. Total **54 attempts**, **51 successful generations**, **3 failed attempts**. Timed-out slugs: maximum-subarray, largest-rectangle-in-histogram, kth-smallest-element-in-a-bst.
- Recorded generator usage across available attempt records: **782,836 input** and **28,112 output** tokens (average **15,656.7 / 562.2** per problem). Cached input: **572,032**; reasoning output: **4,585**. The three timeouts have unknown usage, not zero usage. These figures exclude Codex effort spent manually preparing and reviewing facts.
- Factual coverage: **98 examples**, **170 constraint entries**, **200 four-language templates**, and **72 staged canonical approaches**. Optional follow-ups and mandatory complexity/in-place rules are distinguished in the factual inputs.

## Per-problem source and editorial review

Every source title links to its official page. `Input / output` is recorded Codex usage; attempt count includes failed timeouts. All rows passed factual shape review and importer validation using temporary test-only approved copies. Review notes describe changes from the raw draft.

| # | Official source / selected problem | Difficulty | Examples | Constraints | Approaches | Attempts | Input / output tokens | Independent editorial review |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 5 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Medium | 2 | 2 | 1 | 2 | 31074 / 1115 | Corrected ambiguous example output and regenerated; kept center expansion as the sole approach. |
| 17 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | Medium | 2 | 2 | 2 | 1 | 14628 / 623 | Reworded a technical recognition clue. |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Medium | 2 | 3 | 2 | 1 | 15570 / 591 | Approaches and teaching copy reviewed; no substantive edit. |
| 23 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Hard | 2 | 6 | 2 | 1 | 15584 / 646 | Simplified recognition or thinking wording; core approach retained. |
| 25 | [Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | Hard | 2 | 3 | 1 | 1 | 15599 / 634 | Kept iterative group reversal to avoid thousands of recursive calls. |
| 26 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Easy | 2 | 3 | 1 | 1 | 15594 / 292 | Approaches and teaching copy reviewed; no substantive edit. |
| 34 | [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Medium | 2 | 4 | 1 | 1 | 15600 / 431 | Approaches and teaching copy reviewed; no substantive edit. |
| 35 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Easy | 2 | 4 | 1 | 1 | 14626 / 416 | Approaches and teaching copy reviewed; no substantive edit. |
| 48 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | Medium | 1 | 3 | 2 | 1 | 15554 / 549 | Approaches and teaching copy reviewed; no substantive edit. |
| 51 | [N-Queens](https://leetcode.com/problems/n-queens/) | Hard | 2 | 3 | 1 | 1 | 15580 / 594 | Simplified recognition or thinking wording; core approach retained. |
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Medium | 2 | 2 | 2 | 2 | 14611 / 601 | Approaches and teaching copy reviewed; no substantive edit. |
| 54 | [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | Medium | 1 | 4 | 2 | 1 | 15545 / 573 | Approaches and teaching copy reviewed; no substantive edit. |
| 57 | [Insert Interval](https://leetcode.com/problems/insert-interval/) | Medium | 2 | 5 | 1 | 1 | 15625 / 328 | Approaches and teaching copy reviewed; no substantive edit. |
| 62 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Medium | 2 | 2 | 1 | 1 | 15541 / 621 | Kept one-dimensional DP; dropped binomial variant with cross-language overflow risk. |
| 71 | [Simplify Path](https://leetcode.com/problems/simplify-path/) | Medium | 2 | 3 | 1 | 1 | 15568 / 434 | Simplified recognition or thinking wording; core approach retained. |
| 72 | [Edit Distance](https://leetcode.com/problems/edit-distance/) | Medium | 2 | 2 | 2 | 1 | 14595 / 569 | Simplified recognition or thinking wording; core approach retained. |
| 75 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | Medium | 2 | 3 | 2 | 1 | 15587 / 533 | Approaches and teaching copy reviewed; no substantive edit. |
| 76 | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Hard | 2 | 5 | 1 | 1 | 15582 / 352 | Approaches and teaching copy reviewed; no substantive edit. |
| 84 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Hard | 2 | 3 | 1 | 2 | 15553 / 612 | Kept monotonic stack; dropped recursive range-minimum alternative. |
| 90 | [Subsets II](https://leetcode.com/problems/subsets-ii/) | Medium | 2 | 2 | 1 | 1 | 15555 / 506 | Approaches and teaching copy reviewed; no substantive edit. |
| 91 | [Decode Ways](https://leetcode.com/problems/decode-ways/) | Medium | 2 | 3 | 2 | 1 | 15553 / 568 | Approaches and teaching copy reviewed; no substantive edit. |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Medium | 2 | 5 | 1 | 1 | 15598 / 516 | Replaced recursive construction with an iterative traversal stack for depth 3000. |
| 112 | [Path Sum](https://leetcode.com/problems/path-sum/) | Easy | 2 | 3 | 1 | 1 | 14622 / 466 | Kept iterative depth-first search for trees up to 5000 nodes. |
| 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Hard | 2 | 2 | 1 | 1 | 15545 / 639 | Kept iterative postorder to avoid deep recursion; simplified recognition clues. |
| 127 | [Word Ladder](https://leetcode.com/problems/word-ladder/) | Hard | 2 | 7 | 1 | 1 | 15618 / 723 | Kept simpler breadth-first search; changed related card to Clone Graph. |
| 131 | [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | Medium | 2 | 2 | 2 | 1 | 15542 / 669 | Simplified recognition or thinking wording; core approach retained. |
| 136 | [Single Number](https://leetcode.com/problems/single-number/) | Easy | 2 | 3 | 1 | 1 | 14615 / 266 | Approaches and teaching copy reviewed; no substantive edit. |
| 139 | [Word Break](https://leetcode.com/problems/word-break/) | Medium | 2 | 5 | 2 | 1 | 15572 / 794 | Simplified recognition or thinking wording; core approach retained. |
| 141 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Easy | 2 | 3 | 2 | 1 | 14616 / 547 | Approaches and teaching copy reviewed; no substantive edit. |
| 169 | [Majority Element](https://leetcode.com/problems/majority-element/) | Easy | 2 | 4 | 2 | 1 | 14614 / 551 | Approaches and teaching copy reviewed; no substantive edit. |
| 199 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Medium | 2 | 2 | 2 | 1 | 15543 / 496 | Approaches and teaching copy reviewed; no substantive edit. |
| 213 | [House Robber II](https://leetcode.com/problems/house-robber-ii/) | Medium | 2 | 2 | 1 | 1 | 14593 / 274 | Simplified recognition or thinking wording; core approach retained. |
| 215 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium | 2 | 2 | 2 | 1 | 15580 / 559 | Approaches and teaching copy reviewed; no substantive edit. |
| 230 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Medium | 2 | 2 | 1 | 2 | 15570 / 703 | Dropped augmentation approach that omitted preprocessing and required extra metadata. |
| 239 | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Hard | 2 | 3 | 2 | 1 | 15564 / 674 | Approaches and teaching copy reviewed; no substantive edit. |
| 240 | [Search a 2D Matrix II](https://leetcode.com/problems/search-a-2d-matrix-ii/) | Medium | 2 | 6 | 2 | 1 | 14666 / 632 | Approaches and teaching copy reviewed; no substantive edit. |
| 297 | [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | Hard | 2 | 3 | 1 | 1 | 15578 / 604 | Kept level-order Codec for trees up to 10000 nodes. |
| 300 | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | Medium | 2 | 2 | 2 | 1 | 15558 / 585 | Approaches and teaching copy reviewed; no substantive edit. |
| 394 | [Decode String](https://leetcode.com/problems/decode-string/) | Medium | 2 | 5 | 2 | 1 | 15580 / 579 | Simplified recognition or thinking wording; core approach retained. |
| 416 | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | Medium | 2 | 2 | 2 | 1 | 15528 / 601 | Approaches and teaching copy reviewed; no substantive edit. |
| 417 | [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Medium | 2 | 4 | 1 | 1 | 15570 / 650 | Kept reverse breadth-first search to avoid recursion on a 200x200 grid. |
| 438 | [Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | Medium | 2 | 2 | 1 | 1 | 15554 / 409 | Approaches and teaching copy reviewed; no substantive edit. |
| 496 | [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | Easy | 2 | 4 | 2 | 1 | 15628 / 630 | Approaches and teaching copy reviewed; no substantive edit. |
| 560 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | 2 | 3 | 1 | 1 | 15562 / 540 | Dropped O(n^2) baseline at n <= 20000. |
| 572 | [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) | Easy | 2 | 3 | 1 | 1 | 14642 / 734 | Replaced recursive comparisons with explicit stacks at depths 2000/1000. |
| 733 | [Flood Fill](https://leetcode.com/problems/flood-fill/) | Easy | 2 | 6 | 1 | 1 | 15635 / 664 | Kept breadth-first fill to avoid recursion on a full grid; simplified signals. |
| 743 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Medium | 2 | 7 | 2 | 1 | 15612 / 713 | Simplified recognition or thinking wording; core approach retained. |
| 977 | [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) | Easy | 2 | 3 | 1 | 1 | 15589 / 438 | Approaches and teaching copy reviewed; no substantive edit. |
| 1011 | [Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | Medium | 2 | 2 | 1 | 1 | 15575 / 408 | Approaches and teaching copy reviewed; no substantive edit. |
| 1192 | [Critical Connections in a Network](https://leetcode.com/problems/critical-connections-in-a-network/) | Hard | 2 | 6 | 1 | 1 | 14643 / 460 | Replaced recursive low-link search with explicit DFS frames; removed jargon. |

## Editorial findings

- The primary generated algorithms were generally sound. I removed or replaced recursive approaches where official maximum depths can exceed common Python/JavaScript stacks, and removed a quadratic Subarray Sum baseline likely to time out at the maximum input size. The staged JSON records those edits; the raw drafts remain available for comparison, including the archived earlier palindrome draft.
- The generated Kth Smallest augmentation alternative omitted preprocessing and assumed metadata not in the provided `TreeNode`; it was removed. The Manacher alternative for a 1,000-character palindrome task was correct but needlessly hard to teach, so center expansion is the sole staged approach.
- Recognition Signals and related-card reasons were rewritten in plain language where the generated or initial text was generic or implementation-focused. Each new related card points to an existing or newly staged catalog identity; cards outside the original 60 are intentional and require the same-batch import to become supported.
- No full Starter Code or Full Solution was generated in this pilot. Policy 9 was exercised with a mocked provider only. Algorithm metadata review does not establish future Groq answer correctness.

## Importer and integration verification

- All staged files remain unapproved. The focused test creates temporary copies with `reviewed: true` inside a disposable migrated SQLite database and discards them after the test.
- Fresh database: seed the original 40, import the already-approved 20, then import the 50 test-only copies. Result: **110 real Problem rows** and **440 language templates**. Importer validation and plan passed; reapply reported all 50 unchanged; SQLite foreign-key check passed.
- A full row-and-child snapshot confirmed all original 60 IDs and content remained unchanged. Every new problem has exactly one primary approach and four successful problem-context lookups. Representative problem/related API routes and one Policy 9 request passed with a mocked provider.
- All 50 Python stubs parsed; all 50 Java stubs compiled with temporary provided-node declarations; all 50 JavaScript stubs passed `node --check`. A C++ compiler is unavailable on this device, so C++ compilation is **NOT_RUN**. The four method contracts per problem require final owner spot-check against the live LeetCode editor, especially the two-method Codec interface.
- Existing frontend tests: **104 passed**; production build: **passed**. The final backend suite on the completed staged data: **155 passed in 133.093 seconds**. All 100 factual/staged JSON files parse, and no new file has trailing whitespace. `git diff --check` is clean.
- The main SQLite file was never an import target. Its SHA-256 remained `85CD54DD0B20D18ACD643F5789E002318F42953C6EA90404A9BF3DC92D73B332` before and after this pilot.

## Remaining review concerns

- C++ stubs were reviewed as entry-point contracts but could not be compiled on this device. The exact current LeetCode editor snippets were not available in the text-only official pages; the project owner should spot-check all four language contracts, especially `Codec`, before approval.
- The manually revised iterative approaches for tree construction, critical connections, and subtree comparison passed importer/context checks but have not yet produced or executed Policy 9 full solutions. They need careful owner review and later isolated answer testing.
- No live Groq generation or user-facing teaching evaluation was performed for these 50 problems. The mocked Policy 9 request proves wiring and context shape only.
- Public-page access supported factual review; no redistribution license was identified or claimed. Staged descriptions are original restatements, and publication remains gated on the owner's source/provenance review.

## Files for owner review

- Review all 50 files under [`backend/catalog/staged_110/`](catalog/staged_110/); these are the proposed catalog records and remain unapproved.
- Check source facts and four-language contracts under [`backend/catalog/facts_110/`](catalog/facts_110/). The official URL and provenance are in each file.
- The raw Codex drafts are in ignored `backend/catalog/drafts/pilot_110/*.json`; per-call usage and outcome checkpoints are in `backend/catalog/drafts/pilot_110/.checkpoints/*.json`, with the CLI's latest run summary at `backend/catalog/drafts/pilot_110/report.md`. They are not approved importer input.
- The first Longest Palindromic Substring draft was preserved in ignored `backend/catalog/drafts/pilot_110/.archives/` before its factual example was corrected and regenerated.
- Focused disposable integration test: [`backend/tests/test_catalog_pilot_110.py`](tests/test_catalog_pilot_110.py).

Do not move these staged records into `backend/catalog/problems/` or import them into the main SQLite database until the project owner explicitly approves the editorial content.
