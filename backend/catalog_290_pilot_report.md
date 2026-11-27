# LeetCoach 225 to 290 catalog pilot

Date: 2026-11-27

## Result

The pilot produced exactly 65 factual inputs, 65 preserved raw Codex drafts, and 65 corrected staged records. Every staged record remains unapproved with `provenance.reviewed: false`. The batch contains 13 Easy, 39 Medium, and 13 Hard problems with 107 total approaches.

The disposable import reached exactly 290 real problems and 1,160 real-problem language templates. It preserved all 225 existing problems and their child records, passed foreign-key checks, and was unchanged on repeat import. The actual FastAPI database was not modified.

## Selected problems and editorial outcomes

`PASS` means the facts, contracts, approaches, complexity, teaching content, and recognition signals passed the final Codex review. `PASS — corrected` identifies a staged record that needed a factual, contract, safety, or teaching correction after generation. Raw generated drafts remain unchanged.

| # | Slug | Difficulty | Primary pattern | Outcome |
| ---: | --- | --- | --- | --- |
| 8 | `string-to-integer-atoi` | Medium | String Parsing | PASS |
| 12 | `integer-to-roman` | Medium | Greedy | PASS |
| 24 | `swap-nodes-in-pairs` | Medium | Linked List Pointer Rewiring | PASS |
| 29 | `divide-two-integers` | Medium | Bit Manipulation | PASS |
| 37 | `sudoku-solver` | Hard | Backtracking / Constraint Propagation | PASS — corrected |
| 50 | `powx-n` | Medium | Binary Exponentiation | PASS |
| 58 | `length-of-last-word` | Easy | Linear Scan | PASS |
| 59 | `spiral-matrix-ii` | Medium | Matrix Simulation | PASS |
| 66 | `plus-one` | Easy | Carry Propagation | PASS |
| 69 | `sqrtx` | Easy | Binary Search on Answer | PASS |
| 80 | `remove-duplicates-from-sorted-array-ii` | Medium | Two Pointers | PASS |
| 81 | `search-in-rotated-sorted-array-ii` | Medium | Duplicate-Aware Binary Search | PASS |
| 82 | `remove-duplicates-from-sorted-list-ii` | Medium | Linked List / Two Pointers | PASS |
| 87 | `scramble-string` | Hard | Interval Dynamic Programming | PASS |
| 89 | `gray-code` | Medium | Bit Manipulation | PASS |
| 95 | `unique-binary-search-trees-ii` | Medium | Divide and Conquer | PASS |
| 96 | `unique-binary-search-trees` | Medium | Dynamic Programming / Catalan Numbers | PASS — corrected |
| 99 | `recover-binary-search-tree` | Medium | Morris Inorder Traversal | PASS — corrected |
| 106 | `construct-binary-tree-from-inorder-and-postorder-traversal` | Medium | Iterative Stack Reconstruction | PASS — corrected |
| 109 | `convert-sorted-list-to-binary-search-tree` | Medium | Inorder Simulation | PASS |
| 113 | `path-sum-ii` | Medium | Iterative DFS with Path State | PASS — corrected |
| 117 | `populating-next-right-pointers-in-each-node-ii` | Medium | Next-Pointer Level Scan | PASS — corrected |
| 129 | `sum-root-to-leaf-numbers` | Medium | Tree DFS with Path State | PASS |
| 132 | `palindrome-partitioning-ii` | Hard | Dynamic Programming | PASS |
| 135 | `candy` | Hard | Two-Direction Greedy | PASS — corrected |
| 147 | `insertion-sort-list` | Medium | Insertion Sort | PASS |
| 149 | `max-points-on-a-line` | Hard | Normalized Slope Hashing | PASS |
| 151 | `reverse-words-in-a-string` | Medium | String Parsing | PASS |
| 165 | `compare-version-numbers` | Medium | Two Pointers | PASS |
| 166 | `fraction-to-recurring-decimal` | Medium | Long Division / Cycle Detection | PASS |
| 172 | `factorial-trailing-zeroes` | Medium | Mathematics | PASS — corrected |
| 179 | `largest-number` | Medium | Greedy Sorting | PASS |
| 187 | `repeated-dna-sequences` | Medium | Sliding Window / Rolling Hash | PASS |
| 203 | `remove-linked-list-elements` | Easy | Sentinel Node | PASS — corrected |
| 223 | `rectangle-area` | Medium | Geometry / Inclusion-Exclusion | PASS — corrected |
| 224 | `basic-calculator` | Hard | Stack / Expression Parsing | PASS — corrected |
| 229 | `majority-element-ii` | Medium | Boyer-Moore Voting | PASS — corrected |
| 257 | `binary-tree-paths` | Easy | Tree Traversal / Backtracking | PASS |
| 275 | `h-index-ii` | Medium | Binary Search | PASS |
| 301 | `remove-invalid-parentheses` | Hard | Backtracking | PASS |
| 304 | `range-sum-query-2d-immutable` | Medium | 2D Prefix Sum | PASS |
| 313 | `super-ugly-number` | Medium | Dynamic Programming / Multiple Pointers | PASS — corrected |
| 315 | `count-of-smaller-numbers-after-self` | Hard | Fenwick Tree | PASS |
| 316 | `remove-duplicate-letters` | Medium | Greedy Monotonic Stack | PASS |
| 318 | `maximum-product-of-word-lengths` | Medium | Bitmasking | PASS |
| 331 | `verify-preorder-serialization-of-a-binary-tree` | Medium | Tree Serialization / Slot Counting | PASS — corrected |
| 341 | `flatten-nested-list-iterator` | Medium | Lazy Stack Iterator | PASS — corrected |
| 344 | `reverse-string` | Easy | Two Pointers | PASS |
| 349 | `intersection-of-two-arrays` | Easy | Hashing | PASS |
| 354 | `russian-doll-envelopes` | Hard | Sorting / Longest Increasing Subsequence | PASS — corrected |
| 355 | `design-twitter` | Medium | Heap / K-Way Merge | PASS — corrected |
| 373 | `find-k-pairs-with-smallest-sums` | Medium | K-Way Merge | PASS |
| 374 | `guess-number-higher-or-lower` | Easy | Binary Search | PASS — corrected |
| 387 | `first-unique-character-in-a-string` | Easy | Counting | PASS |
| 395 | `longest-substring-with-at-least-k-repeating-characters` | Medium | Sliding Window | PASS |
| 403 | `frog-jump` | Hard | Dynamic Programming | PASS — corrected |
| 406 | `queue-reconstruction-by-height` | Medium | Greedy Sorting | PASS |
| 410 | `split-array-largest-sum` | Hard | Binary Search on Answer | PASS |
| 421 | `maximum-xor-of-two-numbers-in-an-array` | Medium | Greedy Bitwise Construction | PASS |
| 455 | `assign-cookies` | Easy | Greedy Matching | PASS |
| 509 | `fibonacci-number` | Easy | Dynamic Programming | PASS |
| 632 | `smallest-range-covering-elements-from-k-lists` | Hard | K-Way Merge | PASS |
| 724 | `find-pivot-index` | Easy | Prefix Sum | PASS |
| 746 | `min-cost-climbing-stairs` | Easy | Dynamic Programming | PASS |
| 847 | `shortest-path-visiting-all-nodes` | Hard | Bitmask State BFS | PASS |

The set covers arrays, strings, parsing, linked lists, binary trees, graph state search, heaps, stacks, queues, binary search, greedy algorithms, dynamic programming, backtracking, prefix sums, bit manipulation, geometry, mathematics, and design problems.

## Source and factual review

Each fact file records the canonical official URL `https://leetcode.com/problems/{slug}/`, a fixed verification timestamp, `collectionMethod: manual_review`, and `reuseBasis: original_editorial`. Titles, numbers, difficulties, requirements, examples, constraints, optional follow-ups, and submission entry points were reviewed individually against official public problem-page evidence. Direct terminal page requests returned HTTP 403, so the review used individually retrieved official indexed page content. No automated scraper or LeetCode GraphQL collection was used.

Descriptions and teaching prose are original restatements. The provenance explicitly makes no redistribution-license claim. Runtime and memory limits remain null because no authoritative per-problem limits were available.

Three factual transcription issues found during review were corrected in both facts and staged copies:

- `candy`: corrected the official `2 * 10^4` length and rating bounds.
- `design-twitter`: added the official `followerId != followeeId` rule.
- `rectangle-area`: corrected all four rectangle endpoint constraints to strict lower/upper ordering.

Three custom interface records received missing compilation context without changing their entry points:

- `flatten-nested-list-iterator`: added the required standard collection imports/includes around the provided `NestedInteger` interface.
- `guess-number-higher-or-lower`: added the C++ standard exception include around the provided `GuessGame` contract.
- `populating-next-right-pointers-in-each-node-ii`: added the C++ standard exception include around the provided `Node` contract.

## Editorial review corrections

All 65 staged files differ from their preserved raw drafts because the existing generator deliberately leaves related-problem metadata for manual curation. Each staged record now has one reviewed related card whose title and difficulty come from the existing catalog or this batch. The card is placed in Easier, Similar, or Harder by verified difficulty, never points to the same slug, and contains an original one-sentence teaching reason.

Nineteen staged records also needed confirmed factual, language-safety, algorithm-selection, contract, or teaching-label corrections:

- `basic-calculator`: replaced the recursion-depth-sensitive secondary parser with iterative operator/value stacks for inputs up to 300,000 characters.
- `construct-binary-tree-from-inorder-and-postorder-traversal`: made the iterative stack reconstruction primary because a 3,000-node skewed tree can exceed common Python recursion limits.
- `path-sum-ii`: replaced recursive backtracking with explicit-stack DFS because a valid tree may contain 5,000 nodes.
- `frog-jump`: replaced recursive memoized search with iterative state BFS for the 2,000-stone maximum.
- `remove-linked-list-elements`: removed the recursion-based secondary approach because a valid 10,000-node list can exceed common call-stack limits.
- `super-ugly-number`: explicitly requires widened candidate multiplication before the guaranteed 32-bit result is selected.
- `factorial-trailing-zeroes`, `majority-element-ii`, and `recover-binary-search-tree`: clearly label accepted secondary approaches that do not meet optional logarithmic-time or constant-space follow-ups.
- `sudoku-solver`, `unique-binary-search-trees`, `super-ugly-number`, `verify-preorder-serialization-of-a-binary-tree`, and `russian-doll-envelopes`: replaced sentence-like generated pattern fields with stable algorithm-pattern names.
- `candy`, `design-twitter`, `rectangle-area`, `flatten-nested-list-iterator`, `guess-number-higher-or-lower`, and `populating-next-right-pointers-in-each-node-ii`: incorporated the factual and contract corrections listed above.

All 107 final approaches have exactly one primary approach per problem, contiguous display order, valid complexity explanations, two to four Thinking Steps, and two to three problem-specific Recognition Signals. No substantive algorithm defect remains known in the staged set.

## Codex generator run

- Authentication: local ChatGPT-authenticated Codex CLI
- Model: `gpt-5.6-sol`
- Reasoning effort: `medium`
- Calls: 65
- First-pass structured successes: 65
- Failures: 0
- Timeouts: 0
- Retries: 0
- Checkpoints: 65 complete
- Recorded input tokens: 1,041,549
- Recorded cached input tokens: 817,920, or 78.53% of input
- Recorded output tokens: 35,004
- Recorded reasoning output tokens: 5,746
- Average per problem: 16,023.8 input, 12,583.4 cached input, 538.5 output, and 88.4 reasoning tokens
- Observed batch wall span from first to last checkpoint: about 14 minutes 32 seconds

Six raw checkpoint fingerprints are intentionally stale after verified factual/template corrections to `candy`, `design-twitter`, `rectangle-area`, `flatten-nested-list-iterator`, `guess-number-higher-or-lower`, and `populating-next-right-pointers-in-each-node-ii`. The raw drafts and original fingerprints remain preserved. The corrected staged records match the corrected fact files and were not regenerated.

## Automated verification

### Staged validation

- 65 fact files, 65 raw drafts, and 65 staged files
- 65 unique slugs and LeetCode numbers
- Difficulty distribution exactly 13 Easy, 39 Medium, and 13 Hard
- Zero slug overlap with the existing catalog
- All staged records pass `validate_draft`
- All `FACT_FIELDS` match their corresponding reviewed fact inputs
- Every staged record remains `reviewed: false`

### Submission contracts

All 260 submission shells passed the available language check:

- Python: 65/65 parsed with Python 3.13 `compile`
- JavaScript: 65/65 passed `node --check`
- Java: 65/65 compiled with JDK 25 `javac` and minimal judge-provided type stubs
- C++: 65/65 compiled as C++17 with WSL `/usr/bin/g++` and minimal judge-provided type stubs

The checks validate syntax and declared interfaces. They do not execute solution algorithms because these files are submission contracts, not implementations.

### Disposable database and API

`tests/test_catalog_pilot_290.py` passed and verified:

- 65 creates and no updates or child deletions
- exactly 290 real problems
- exactly 1,160 real-problem language templates
- preservation of the original 225 problem snapshots
- repeat import returns all 65 as unchanged
- no foreign-key violations
- all four language contexts resolve for every new primary approach
- representative problem and related routes return HTTP 200
- mocked Policy 9 linked guidance receives the requested canonical approach and Java submission template

### Complete suites

- Backend: 158 tests passed in 158.970 seconds
- Frontend: 104 tests passed across 6 files
- Frontend production build: passed with TypeScript and Vite
- `git diff --check`: passed
- Real Groq calls: 0

## Main database preservation

The actual `backend/leetcoach.db` remained unchanged. It still contains 227 physical problem rows and 908 templates, representing the 225 real catalog problems plus two existing synthetic rows and their templates.

SHA-256 before and after verification:

`5820D2587AC3F2262603F17693D0F910203CDC6F3FD1215DFCCF58CE689B1418`

## Remaining limitations

- The staged records are deliberately unapproved and were not imported into the main database.
- This phase validates factual context, interfaces, metadata, and mocked Policy 9 integration. It does not establish live LLM Starter Code or Full Solution correctness for these 65 problems.
- Submission shells compile, but judge-provided types were represented by minimal local stubs. LeetCode's complete hidden harness was not available.
- Official page access through direct terminal HTTP requests was blocked. The manual review used official indexed page content and retained the canonical official URL for every record.

No substantive blocker remains for the user's approval review.

## Review locations

- Reviewed factual inputs: `backend/catalog/facts_290/`
- Corrected unapproved records: `backend/catalog/staged_290/`
- Preserved raw drafts: `backend/catalog/drafts/pilot_290/*.json`
- Per-problem usage and fingerprints: `backend/catalog/drafts/pilot_290/.checkpoints/`
- Generator report: `backend/catalog/drafts/pilot_290/report.md`
- Disposable integration test: `backend/tests/test_catalog_pilot_290.py`

The `drafts/pilot_290` directory is intentionally ignored by Git. Facts, staged records, this report, and the focused test are visible working-tree changes for review.
