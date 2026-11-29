# LeetCoach 420 → 485 Catalog Pilot Report

Date: 2026-11-28 (America/Los_Angeles)

## Outcome

The pilot produced exactly 65 new, unapproved catalog records: 13 Easy, 39 Medium, and 13 Hard. The staged batch contains 95 canonical approaches, exactly one primary approach per problem, four submission templates per problem, reviewed Thinking Steps and Recognition Signals, and problem-specific related cards. Every staged record remains `provenance.reviewed: false` pending explicit approval.

A disposable migrated SQLite database reached exactly 485 real problems and 1,940 real-problem language templates. Snapshot comparison preserved every existing 420-problem record and child row. The actual `backend/leetcoach.db` was not modified; its SHA-256 remained `D1AE181FF59F6F165CC9E1F93339E304752BE9815EB1FD56E28F37EE5200CFD2`.

## Factual review and provenance

Each problem was individually reviewed against its official public LeetCode problem page on 2026-11-28. Facts include the official identity, difficulty, visible examples, constraints, rules outside the constraint block, mandatory complexity or in-place clauses, optional follow-ups, and the Python, Java, JavaScript, and C++ submission contracts. Descriptions and explanations are original restatements. No authenticated collection endpoint, automated scraper, copyrighted solution, invented runtime/memory limit, or unverified redistribution permission was used.

One identity correction was made after generation: problem 454 uses the canonical official slug `4sum-ii`, not `four-sum-ii`. The factual and staged records use the corrected slug. The original raw draft and checkpoint remain preserved under the historical slug.

## Selection and editorial review

All generated records were independently reviewed for algorithm validity, realistic complexity, worst-case constraints, recursion depth, overflow, language-specific behavior, approach suitability, teaching quality, and related-card relevance.

| # | Problem | Difficulty | Primary algorithm category | Review result |
| ---: | --- | --- | --- | --- |
| 9 | Palindrome Number | Easy | Digit manipulation | Pass |
| 28 | Find the Index of the First Occurrence in a String | Easy | Prefix-function string matching | Pass |
| 38 | Count and Say | Medium | Simulation | Pass |
| 60 | Permutation Sequence | Hard | Combinatorial direct construction | Pass |
| 119 | Pascal's Triangle II | Easy | Combinatorics | Pass |
| 145 | Binary Tree Postorder Traversal | Easy | Depth-first traversal | Pass |
| 164 | Maximum Gap | Medium | Bucketization | Pass |
| 168 | Excel Sheet Column Title | Easy | Bijective base conversion | Pass |
| 171 | Excel Sheet Column Number | Easy | Bijective base conversion | Pass; pattern label clarified |
| 204 | Count Primes | Medium | Sieve / prime preprocessing | Pass |
| 220 | Contains Duplicate III | Hard | Bucketization | Pass |
| 233 | Number of Digit One | Hard | Positional digit contribution | Pass; wide-integer guidance added |
| 237 | Delete Node in a Linked List | Medium | In-place linked-list update | Pass |
| 258 | Add Digits | Easy | Number theory | Pass; pattern labels clarified |
| 263 | Ugly Number | Easy | Prime-factor reduction | Pass; pattern label clarified |
| 264 | Ugly Number II | Medium | Dynamic programming | Pass |
| 284 | Peeking Iterator | Medium | Cached iterator lookahead | Pass |
| 290 | Word Pattern | Easy | Bidirectional mapping | Pass |
| 299 | Bulls and Cows | Medium | Frequency counting | Pass |
| 306 | Additive Number | Medium | Backtracking / enumeration | Pass |
| 319 | Bulb Switcher | Medium | Mathematics | Pass |
| 321 | Create Maximum Number | Hard | Greedy monotonic stack | Pass |
| 324 | Wiggle Sort II | Medium | Selection and three-way partition | Pass |
| 330 | Patching Array | Hard | Greedy coverage | Pass; wide-integer guidance added |
| 342 | Power of Four | Easy | Bit manipulation | Pass |
| 345 | Reverse Vowels of a String | Easy | Two pointers | Pass |
| 352 | Data Stream as Disjoint Intervals | Hard | Bounded presence structure | Pass; portable primary approach selected |
| 357 | Count Numbers with Unique Digits | Medium | Permutation counting | Pass |
| 372 | Super Pow | Medium | Modular arithmetic | Pass |
| 375 | Guess Number Higher or Lower II | Medium | Interval dynamic programming | Pass |
| 384 | Shuffle an Array | Medium | Fisher–Yates randomization | Pass |
| 385 | Mini Parser | Medium | Stack parsing | Pass; recursion-risk secondary removed |
| 386 | Lexicographical Numbers | Medium | Implicit-trie traversal | Pass; pattern label clarified |
| 389 | Find the Difference | Easy | Bitwise cancellation | Pass |
| 391 | Perfect Rectangle | Hard | Geometric invariants | Pass; wide-integer guidance added |
| 393 | UTF-8 Validation | Medium | Bit-pattern simulation | Pass |
| 396 | Rotate Function | Medium | Rolling recurrence | Pass; wide-integer guidance added |
| 397 | Integer Replacement | Medium | Greedy bit reasoning | Pass; wide-integer guidance added |
| 398 | Random Pick Index | Medium | Indexed grouping | Pass |
| 400 | Nth Digit | Medium | Block counting | Pass; wide-integer guidance added |
| 413 | Arithmetic Slices | Medium | Dynamic programming | Pass |
| 419 | Battleships in a Board | Medium | Grid component starts | Pass |
| 423 | Reconstruct Original Digits from English | Medium | Frequency deduction | Pass |
| 429 | N-ary Tree Level Order Traversal | Medium | Queue-based BFS | Pass; recursion-risk secondary removed |
| 430 | Flatten a Multilevel Doubly Linked List | Medium | Iterative depth-first traversal | Pass; recursion-risk secondary removed |
| 454 | 4Sum II | Medium | Meet in the middle | Pass; canonical slug corrected |
| 457 | Circular Array Loop | Medium | Fast and slow pointers | Pass |
| 462 | Minimum Moves to Equal Array Elements II | Medium | Median selection | Pass |
| 464 | Can I Win | Medium | State-compression game DP | Pass |
| 467 | Unique Substrings in Wraparound String | Medium | Dynamic programming | Pass |
| 468 | Validate IP Address | Medium | Finite-state parsing | Pass |
| 477 | Total Hamming Distance | Medium | Bit contribution counting | Pass |
| 486 | Predict the Winner | Medium | Interval dynamic programming | Pass |
| 488 | Zuma Game | Hard | Memoized state-space search | Pass |
| 491 | Non-decreasing Subsequences | Medium | Backtracking | Pass |
| 508 | Most Frequent Subtree Sum | Medium | Iterative postorder traversal | Pass; recursive primary replaced for depth safety |
| 514 | Freedom Trail | Hard | Dynamic programming | Pass |
| 546 | Remove Boxes | Hard | Interval dynamic programming | Pass |
| 592 | Fraction Addition and Subtraction | Medium | Parsing and fraction reduction | Pass |
| 741 | Cherry Pickup | Hard | Synchronized-path dynamic programming | Pass |
| 818 | Race Car | Hard | Dynamic programming | Pass |
| 887 | Super Egg Drop | Hard | Moves-based dynamic programming | Pass; complexity corrected |
| 959 | Regions Cut By Slashes | Medium | Iterative graph components | Pass; recursive traversals replaced for depth safety |
| 990 | Satisfiability of Equality Equations | Medium | Disjoint-set union | Pass |
| 997 | Find the Town Judge | Easy | Degree counting | Pass |

### Substantive staged corrections

Raw model drafts were preserved. Corrections were limited to staged copies:

- Corrected the canonical problem-454 slug to `4sum-ii`.
- Shortened five overlong or inconsistent pattern labels without changing algorithms.
- Removed unsafe recursive secondary approaches for Mini Parser, N-ary Tree Level Order Traversal, and Flatten a Multilevel Doubly Linked List.
- Corrected Super Egg Drop's moves-based DP complexity to `O(k * m)`, with worst case `O(k * n)` when only one egg is available.
- Replaced the recursive primary for Most Frequent Subtree Sum with iterative postorder to handle a 10,000-node skewed tree safely.
- Replaced recursive component traversal in both Regions Cut By Slashes approaches with iterative traversal.
- Made the bounded-presence implementation primary for Data Stream as Disjoint Intervals because its public contract maps cleanly across all four languages.
- Added explicit overflow/wide-integer guidance to Integer Replacement, Nth Digit, Number of Digit One, Patching Array, Perfect Rectangle, and Rotate Function.
- Replaced generic related cards with reviewed, problem-specific recommendations for all 65 records.

## Editorial Generator run and token usage

- CLI/authentication: locally installed Codex CLI, authenticated through ChatGPT.
- Model: `gpt-5.6-sol`.
- Reasoning effort: `medium`.
- Command: `py -B -m app.editorial_generator --input-dir catalog/facts_485 --output-dir catalog/drafts/pilot_485` from `backend/`.
- Calls/attempts: 65.
- Generated: 65; skipped: 0; failures: 0; retries: 0; timeouts: 0.
- Input tokens: 1,039,526.
- Cached input tokens: 850,048.
- Output tokens: 34,083.
- Reasoning output tokens: 6,690.
- Average input tokens per problem: 15,992.71.
- Average output tokens per problem: 524.35.
- Recorded checkpoint span: 846.8 seconds (about 14.1 minutes).

After generation, the provenance review timestamp was normalized from a timezone-offset spelling to its equivalent UTC spelling so imported rows compare idempotently. That non-editorial normalization changed the deterministic input fingerprints for all 65 historical checkpoints. The `4sum-ii` correction also leaves its preserved raw file under the old slug. Therefore all raw checkpoints are correctly described as historical/pre-normalization rather than current resumable matches. They were not regenerated because neither change affects the prompt's problem substance or the reviewed editorial algorithms.

## Automated verification

| Check | Result |
| --- | --- |
| Factual inputs | PASS — 65 files |
| Raw generated drafts | PASS — 65 files preserved |
| Staged reviewed records | PASS — 65 files, all `reviewed: false` |
| Difficulty distribution | PASS — 13 Easy / 39 Medium / 13 Hard |
| Existing-catalog overlap | PASS — 0 slugs and 0 problem numbers |
| Importer/editorial schema validation | PASS — 65/65 |
| Exact protected factual-field parity | PASS — 65/65 |
| Approaches / primaries | PASS — 95 approaches; exactly 65 primaries |
| Python submission shells | PASS — 65/65 parsed |
| JavaScript submission shells | PASS — 65/65 passed `node --check` |
| Java submission shells | PASS — 65/65 compiled with judge-type stubs |
| C++ submission shells | PASS — 65/65 compiled as C++17 with judge-type stubs |
| Disposable import plan | PASS — 65 creates, 0 updates, 0 deletes |
| Disposable database totals | PASS — 485 problems, 1,940 language templates |
| Existing 420-record snapshot | PASS — all problem and child data unchanged |
| Repeat import | PASS — 65 unchanged, no writes |
| Foreign-key integrity | PASS — no violations |
| Four-language context retrieval | PASS — 260/260 contexts |
| Problem and related APIs | PASS — all 65 slugs returned HTTP 200 |
| Mocked Policy 9 integration | PASS — policy version 9, no live provider request |
| Backend tests | PASS — 161 tests in 204.988 seconds |
| Frontend tests | PASS — 6 files, 104 tests |
| Frontend production build | PASS — TypeScript and Vite production build |
| `git diff --check` | PASS |
| Main SQLite database | PASS — unchanged SHA-256 |

The disposable database verification used temporary approved copies only. It did not alter staged approval flags or the real FastAPI database.

## Remaining limitations

- Submission-template checks validate syntax and entry-point shape, not algorithm behavior. Local judge-type stubs were used for interfaces such as `Iterator`, `NestedInteger`, tree nodes, and linked-list nodes.
- No generated Full Solution was executed or evaluated in this phase. Live Policy 9 correctness remains **NOT_RUN**; no Groq requests were made.
- Randomized/stateful/custom-judge behavior was not executed against LeetCode's private harness.
- Related-problem cards are editorial recommendations, not evidence of an automated recommendation graph.
- Official-page factual review supports accuracy but does not create or imply a redistribution license.
- The raw checkpoint fingerprints are intentionally historical after the provenance timestamp normalization and canonical slug correction, as documented above.

## Artifact locations

- Reviewed factual inputs: `backend/catalog/facts_485/`
- Corrected, unapproved staged records: `backend/catalog/staged_485/`
- Raw drafts and run report: `backend/catalog/drafts/pilot_485/`
- Usage/resume checkpoints: `backend/catalog/drafts/pilot_485/.checkpoints/`
- Disposable integration regression: `backend/tests/test_catalog_pilot_485.py`
- This report: `backend/catalog_485_pilot_report.md`

## Approval gate

The batch is ready for approval review, but no record has been approved or imported into the main catalog. No commit or push was performed.
