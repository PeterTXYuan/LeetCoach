# LeetCoach 160-to-225 catalog pilot

> Historical generation report: the project owner approved these 65 records on November 27, 2026 after the completed Codex review. Approved copies now live in `catalog/problems/`; the original `catalog/staged_225/` files remain unapproved and unchanged. Import and final verification are recorded in `catalog_225_finalization_report.md`. The preserved original First Bad Version checkpoint remains stale relative to the corrected staged C++ submission shell and was not regenerated.

## Outcome

This generation phase produced exactly **65 new unapproved problems**: **13 Easy, 39 Medium, and 13 Hard**. The 65 unique LeetCode numbers and slugs do not overlap the existing 160-problem catalog. Each official public problem page was reviewed individually on November 26, 2026 (Pacific); factual records use original restatements and record manual-review provenance without claiming a redistribution license. No automated LeetCode collection, Groq call, standalone OpenAI API call, main-database import, approval, commit, or push occurred.

The existing Editorial Generator used the locally ChatGPT-authenticated Codex CLI with `gpt-5.6-sol` and Medium reasoning. Raw output is preserved, while reviewed corrections exist only in `catalog/staged_225/`. Every staged record remains `provenance.reviewed: false`.

## Selected problems and editorial review

| # | Problem | Difficulty | Primary pattern | Review result |
|---:|---|---|---|---|
| 13 | Roman to Integer | Easy | String scan / mapping | Accepted |
| 27 | Remove Element | Easy | Two pointers / in-place array | Accepted |
| 67 | Add Binary | Easy | Carry simulation | Accepted |
| 88 | Merge Sorted Array | Easy | Backward two pointers | Accepted |
| 111 | Minimum Depth of Binary Tree | Easy | BFS | Removed recursion-depth-unsafe secondary DFS |
| 191 | Number of 1 Bits | Easy | Bit manipulation | Accepted |
| 231 | Power of Two | Easy | Bit manipulation | Accepted |
| 234 | Palindrome Linked List | Easy | Fast/slow pointers and reversal | Accepted |
| 278 | First Bad Version | Easy | Boundary binary search | Corrected C++ shell include; raw fingerprint intentionally stale |
| 303 | Range Sum Query - Immutable | Easy | Prefix sums / design | Accepted |
| 350 | Intersection of Two Arrays II | Easy | Frequency counting | Accepted |
| 367 | Valid Perfect Square | Easy | Binary search | Accepted |
| 383 | Ransom Note | Easy | Character counts | Accepted |
| 18 | 4Sum | Medium | Sorting and two pointers | Added explicit 64-bit sum guidance |
| 86 | Partition List | Medium | Stable linked-list partition | Accepted |
| 93 | Restore IP Addresses | Medium | Bounded backtracking | Accepted |
| 97 | Interleaving String | Medium | Dynamic programming | Accepted |
| 103 | Binary Tree Zigzag Level Order Traversal | Medium | BFS | Removed recursion-depth-unsafe secondary DFS |
| 116 | Populating Next Right Pointers in Each Node | Medium | Tree level links | Accepted |
| 120 | Triangle | Medium | Dynamic programming | Accepted |
| 137 | Single Number II | Medium | Bitwise state machine | Accepted; mandatory linear/constant-space rule preserved |
| 142 | Linked List Cycle II | Medium | Floyd cycle detection | Accepted |
| 162 | Find Peak Element | Medium | Binary search | Accepted; mandatory O(log n) rule preserved |
| 173 | Binary Search Tree Iterator | Medium | Lazy inorder stack | Accepted; exact multi-method class retained |
| 201 | Bitwise AND of Numbers Range | Medium | Common bit prefix | Accepted |
| 211 | Design Add and Search Words Data Structure | Medium | Trie / wildcard search | Accepted; exact multi-method class retained |
| 216 | Combination Sum III | Medium | Backtracking | Accepted |
| 227 | Basic Calculator II | Medium | One-pass parser | Accepted; `eval` prohibition retained |
| 241 | Different Ways to Add Parentheses | Medium | Divide and conquer / interval DP | Accepted |
| 274 | H-Index | Medium | Counting buckets | Accepted |
| 279 | Perfect Squares | Medium | Dynamic programming | Accepted |
| 289 | Game of Life | Medium | In-place state encoding | Accepted |
| 310 | Minimum Height Trees | Medium | Leaf trimming | Removed potentially deep-recursive secondary traversal |
| 328 | Odd Even Linked List | Medium | In-place linked-list chains | Accepted; mandatory O(n)/O(1) rule preserved |
| 334 | Increasing Triplet Subsequence | Medium | Greedy thresholds | Accepted |
| 337 | House Robber III | Medium | Tree DP | Reframed primary as iterative postorder and removed recursive alternative |
| 377 | Combination Sum IV | Medium | Ordered-count DP | Removed depth-1000 recursive alternative |
| 380 | Insert Delete GetRandom O(1) | Medium | Array plus hash map | Accepted; exact class and average O(1) rule retained |
| 399 | Evaluate Division | Medium | Weighted graph / union-find | Accepted |
| 402 | Remove K Digits | Medium | Monotonic stack | Accepted |
| 435 | Non-overlapping Intervals | Medium | Greedy interval scheduling | Accepted |
| 437 | Path Sum III | Medium | Prefix sums on a tree | Reframed primary as iterative enter/exit traversal; added 64-bit guidance; removed quadratic alternative |
| 450 | Delete Node in a BST | Medium | Iterative BST deletion | Removed recursion-depth-unsafe secondary approach |
| 452 | Minimum Number of Arrows to Burst Balloons | Medium | Greedy interval scheduling | Added overflow-safe comparator guidance |
| 494 | Target Sum | Medium | Dynamic programming | Accepted |
| 503 | Next Greater Element II | Medium | Monotonic stack | Removed quadratic teaching alternative at n=10,000 |
| 518 | Coin Change II | Medium | Combination-count DP | Accepted |
| 525 | Contiguous Array | Medium | Prefix balance | Accepted |
| 658 | Find K Closest Elements | Medium | Binary-search window | Accepted |
| 713 | Subarray Product Less Than K | Medium | Sliding window | Removed quadratic teaching alternative at n=30,000 |
| 721 | Accounts Merge | Medium | Disjoint set union | Removed recursion-depth-unsafe graph DFS alternative |
| 752 | Open the Lock | Medium | Bidirectional BFS | Accepted |
| 115 | Distinct Subsequences | Hard | Dynamic programming | Added wide-intermediate-count guidance |
| 126 | Word Ladder II | Hard | BFS predecessor DAG | Accepted; output-size constraint retained |
| 174 | Dungeon Game | Hard | Reverse dynamic programming | Accepted |
| 312 | Burst Balloons | Hard | Interval dynamic programming | Accepted |
| 332 | Reconstruct Itinerary | Hard | Lexical Eulerian trail | Accepted |
| 336 | Palindrome Pairs | Hard | Manacher preprocessing and reverse trie | Accepted; mandatory linear-total-length target retained |
| 407 | Trapping Rain Water II | Hard | Boundary min-heap | Accepted |
| 630 | Course Schedule III | Hard | Deadline sort and max heap | Accepted |
| 778 | Swim in Rising Water | Hard | Union-find / minimax path | Accepted |
| 895 | Maximum Frequency Stack | Hard | Frequency-grouped stacks | Removed incorrect lazy-heap alternative |
| 1335 | Minimum Difficulty of a Job Schedule | Hard | Partition dynamic programming | Accepted |
| 1639 | Number of Ways to Form a Target String Given a Dictionary | Hard | Column-frequency DP | Added explicit modulo-at-every-update guidance |
| 1857 | Largest Color Value in a Directed Graph | Hard | Topological color DP | Removed recursion-depth-unsafe DFS alternative |

Final reviewed approach count: **97**. Every problem has one primary approach, one or two total approaches, stable kebab-case IDs, 3–6 Thinking Steps, and 2–3 Recognition Signal bullets. Each staged record also has one manually reviewed related-problem card. All 65 cards resolve to either the existing 160-problem catalog or another staged problem in this batch; no self-links or duplicate links were found.

## Generator execution and usage

- Raw drafts: **65/65 present**; checkpoints: **65/65 present**.
- Model attempts: **65 successful**, **0 failed**, **0 timed out**, **0 retried**, and **0 with unknown usage**.
- Recorded usage: **1,047,223 input tokens**, including **839,936 cached input tokens**, plus **35,857 output tokens** and **5,788 reasoning output tokens**.
- Average per successful problem: **16,111.1 input tokens** and **551.6 output tokens**.
- The initial 13-file run generated all 13 Easy records. The resumed full-directory run generated 52, skipped 12 matching checkpoints, and reported First Bad Version as stale after its reviewed C++ include correction. The old raw draft was preserved and was not regenerated; the corrected staged record matches the reviewed factual input.
- These figures are Editorial Generator usage only. They do not include Codex effort used to research facts, review output, or run repository tests.

## Validation and integration

- Facts: 65 files, 65 unique slugs, 65 unique LeetCode numbers, exact 13/39/13 difficulty distribution, all accepted by the existing reviewed-facts loader.
- Staged records: 65 files, all `reviewed: false`, all accepted by `validate_draft`, with exact factual parity for every `FACT_FIELDS` field.
- Submission shells: **260/260 passed** available syntax/compile checks—Python 65/65, Node `--check` 65/65, Java `javac` 65/65 with platform stubs, and WSL `g++ -std=c++17 -fsyntax-only` 65/65 with platform stubs.
- Disposable database: the focused regression seeded the original 40, imported the existing 120 reviewed JSON records, then test-approved and imported these 65 staged records to reach **225 real problems** and **900 real-problem language templates**.
- Preservation: a complete Problem-and-child snapshot of the original 160 records was identical after import and repeat import.
- Importer: first plan/apply created exactly 65 with no updates or child deletions; repeat apply reported all 65 unchanged.
- Database integrity: foreign-key check passed.
- API/context: all 65 problems exposed a canonical primary and all four requested language contexts; representative problem and related routes returned HTTP 200.
- Policy 9: representative linked guidance passed with a mocked provider and `NOT_RUN` correctness status. **No live Groq call was made.**
- Focused catalog regression: **1/1 passed**.
- Full backend suite: **157/157 passed in 172.890 seconds**. Evaluation-harness tests used fake providers and temporary directories; no external Groq request was made.
- Frontend tests: **104/104 passed**.
- Frontend production build: passed (`tsc && vite build`).

## Limits and remaining review concerns

The four-language checks validate submission-shell syntax and interface shape with lightweight LeetCode type stubs; they do not execute solutions. Policy 9 generation for these new problems, live Starter Code teaching quality, and live Full Solution correctness remain **NOT_RUN**. The importer test uses a disposable database and mocked provider, so the main `backend/leetcoach.db` remains at 160 real problems and is not modified by this phase.

Palindrome Pairs' required linear-total-input target demands a comparatively advanced Manacher-plus-trie implementation; the metadata is valid, but future live Policy 9 testing should specifically verify that generated code actually honors that complexity. Distinct Subsequences can create large intermediate prefix counts even when the final answer is guaranteed to fit 32 bits, so staged guidance explicitly calls for a wider intermediate representation. Related cards are editorial recommendations rather than a recommendation engine.

## Files for project-owner review

- Reviewed factual inputs: `backend/catalog/facts_225/*.json`
- Corrected unapproved records: `backend/catalog/staged_225/*.json`
- Preserved raw Codex drafts: `backend/catalog/drafts/pilot_225/*.json`
- Checkpoints, fingerprints, and per-call usage: `backend/catalog/drafts/pilot_225/.checkpoints/*.json`
- Generator summary: `backend/catalog/drafts/pilot_225/report.md`
- Disposable integration regression: `backend/tests/test_catalog_pilot_225.py`

The ignored raw draft/checkpoint directory is local-only. The facts, staged records, report, and focused regression remain uncommitted and unapproved pending project-owner review.
