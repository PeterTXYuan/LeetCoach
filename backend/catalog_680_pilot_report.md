# LeetCoach 615→680 Catalog Pilot Report

Date: 2026-12-09
Status: **PASS — staged for approval; not imported or approved**

## Outcome

The pilot produced exactly 65 new, non-overlapping catalog records: 13 Easy, 39 Medium, and 13 Hard. All records remain in `catalog/staged_680/` with `provenance.reviewed: false`. The existing Editorial Generator, Catalog Importer, SQLAlchemy schema, and Policy 9 implementation were not changed.

- Existing approved catalog: 615 real problems, 2,460 real-problem language templates.
- Disposable verification catalog: 680 real problems, 2,720 real-problem language templates.
- Import plan: 65 creates, 0 updates, 0 deletes.
- Repeated import: 65 unchanged, 0 creates, 0 updates, 0 deletes.
- Existing 615 problems and all owned child records: byte-for-byte logical snapshot preserved.
- Live database: unchanged (SHA-256 remained `64F3410F79D8F15E8DEF5AE3AD031CA57834BBE0A0BC2B17128AB77BCE8C5CF1`).
- No Groq calls, live Policy 9 generations, approvals, main-database imports, commits, or pushes were performed.

## Selection and editorial review

Official public LeetCode problem pages were reviewed individually for the factual inputs. Descriptions and explanations are original restatements. The records do not claim redistribution rights to LeetCode text. Problem 1419's normal description endpoint was inaccessible during review, so its facts were checked against the indexed official LeetCode problem page; this is recorded as a source-access limitation rather than silently treated as a normal page fetch.

| # | Problem | Difficulty | Primary pattern | Review result |
|---:|---|---|---|---|
| 1304 | Find N Unique Integers Sum up to Zero | Easy | Constructive algorithm | Pass |
| 1309 | Decrypt String from Alphabet to Integer Mapping | Easy | Reverse String Scan | Pass; shortened two overlong generated pattern labels |
| 1310 | XOR Queries of a Subarray | Medium | Prefix XOR | Pass; shortened an overlong generated pattern label |
| 1314 | Matrix Block Sum | Medium | Prefix Sum | Pass; removed a worst-case 100M-neighborhood teaching baseline |
| 1319 | Number of Operations to Make Network Connected | Medium | Union-Find / Connected Components | Pass |
| 1324 | Print Words Vertically | Medium | Simulation | Pass |
| 1325 | Delete Leaves With a Given Value | Medium | Iterative Postorder Traversal | Pass; replaced recursion with iterative postorder for the 3,000-node Python case |
| 1328 | Break a Palindrome | Medium | Greedy | Pass |
| 1329 | Sort the Matrix Diagonally | Medium | Counting Sort | Pass |
| 1331 | Rank Transform of an Array | Easy | Sorting and Hash Map | Pass |
| 1334 | Find the City With the Smallest Number of Neighbors at a Threshold Distance | Medium | All-pairs shortest paths | Pass |
| 1337 | The K Weakest Rows in a Matrix | Easy | Binary Search + Sorting | Pass |
| 1338 | Reduce Array Size to The Half | Medium | Counting / Greedy | Pass |
| 1340 | Jump Game V | Hard | Bottom-Up Dynamic Programming | Pass; retained value-ordered DP and removed recursion-depth risk |
| 1343 | Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold | Medium | Sliding Window | Pass |
| 1345 | Jump Game IV | Hard | Breadth-First Search | Pass; shortened an overlong generated pattern label |
| 1347 | Minimum Number of Steps to Make Two Strings Anagram | Medium | Frequency Counting | Pass |
| 1352 | Product of the Last K Numbers | Medium | Prefix product | Pass; custom multi-method interface verified |
| 1353 | Maximum Number of Events That Can Be Attended | Medium | Greedy scheduling with a min-heap | Pass |
| 1354 | Construct Target Array With Multiple Sums | Hard | Greedy / Heap | Pass |
| 1359 | Count All Valid Pickup and Delivery Options | Hard | Combinatorics | Pass |
| 1362 | Closest Divisors | Medium | Math | Pass |
| 1363 | Largest Multiple of Three | Hard | Greedy | Pass |
| 1365 | How Many Numbers Are Smaller Than the Current Number | Easy | Counting / Prefix Sum | Pass |
| 1366 | Rank Teams by Votes | Medium | Counting + Custom Sorting | Pass |
| 1371 | Find the Longest Substring Containing Vowels in Even Counts | Medium | Prefix State / Bitmask | Pass |
| 1372 | Longest ZigZag Path in a Binary Tree | Medium | Tree traversal with state | Pass |
| 1373 | Maximum Sum BST in Binary Tree | Hard | Iterative Tree DP | Pass; replaced recursion with iterative postorder for the 40,000-node constraint |
| 1375 | Number of Times Binary String Is Prefix-Aligned | Medium | Prefix alignment | Pass |
| 1376 | Time Needed to Inform All Employees | Medium | Tree Traversal | Pass; removed recursive DFS at the 100,000-employee bound |
| 1377 | Frog Position After T Seconds | Hard | Tree DFS | Pass |
| 1380 | Lucky Numbers in a Matrix | Easy | Precomputation | Pass |
| 1381 | Design a Stack With Increment Operation | Medium | Lazy propagation | Pass; custom multi-method interface verified |
| 1383 | Maximum Performance of a Team | Hard | Greedy + Min-Heap | Pass; shortened an overlong generated pattern label |
| 1386 | Cinema Seat Allocation | Medium | Bitmask | Pass |
| 1387 | Sort Integers by The Power Value | Medium | Memoization and sorting | Pass |
| 1388 | Pizza With 3n Slices | Hard | Dynamic Programming | Pass |
| 1390 | Four Divisors | Medium | Bounded factor enumeration | Pass |
| 1391 | Check if There is a Valid Path in a Grid | Medium | Grid as an Implicit Graph | Pass |
| 1392 | Longest Happy Prefix | Hard | KMP | Pass |
| 1394 | Find Lucky Integer in an Array | Easy | Counting | Pass |
| 1395 | Count Number of Teams | Medium | Counting with a fixed middle element | Pass |
| 1400 | Construct K Palindrome Strings | Medium | Greedy / Character Parity | Pass |
| 1402 | Reducing Dishes | Hard | Greedy Sorting | Pass |
| 1403 | Minimum Subsequence in Non-Increasing Order | Easy | Greedy | Pass |
| 1406 | Stone Game III | Hard | Game theory + dynamic programming | Pass |
| 1408 | String Matching in an Array | Easy | Brute Force | Pass |
| 1409 | Queries on a Permutation With Key | Medium | Simulation | Pass |
| 1410 | HTML Entity Parser | Medium | String scanning with fixed token lookup | Pass |
| 1413 | Minimum Value to Get Positive Step by Step Sum | Easy | Prefix Sum | Pass |
| 1414 | Find the Minimum Number of Fibonacci Numbers Whose Sum Is K | Medium | Greedy | Pass |
| 1415 | The k-th Lexicographical String of All Happy Strings of Length n | Medium | Combinatorial counting | Pass |
| 1417 | Reformat The String | Easy | Categorization and Interleaving | Pass |
| 1419 | Minimum Number of Frogs Croaking | Medium | State Machine | Pass; removed an O(n²) baseline at the 100,000-character bound |
| 1420 | Build Array Where You Can Find The Maximum Exactly K Comparisons | Hard | Dynamic programming with prefix sums | Pass |
| 1422 | Maximum Score After Splitting a String | Easy | Prefix counting | Pass |
| 1423 | Maximum Points You Can Obtain from Cards | Medium | Sliding Window | Pass |
| 1431 | Kids With the Greatest Number of Candies | Easy | Two Passes | Pass |
| 1432 | Max Difference You Can Get From Changing an Integer | Medium | Greedy | Pass |
| 1433 | Check If a String Can Break Another String | Medium | Counting / Prefix balance | Pass |
| 1438 | Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit | Medium | Sliding Window | Pass |
| 1441 | Build an Array With Stack Operations | Medium | Simulation | Pass |
| 1442 | Count Triplets That Can Form Two Arrays of Equal XOR | Medium | Prefix XOR + Hash Map | Pass |
| 1447 | Simplified Fractions | Medium | Number Theory / Enumeration | Pass |
| 1451 | Rearrange Words in a Sentence | Medium | Stable Sorting | Pass |

The staged corrections above are substantive, localized edits. Raw Codex drafts remain unchanged. No problem required a second model call.

## Generator run and token accounting

The unchanged Editorial Generator used the locally authenticated Codex CLI with model `gpt-5.6-sol` and `medium` reasoning.

| Metric | Result |
|---|---:|
| Problems requested | 65 |
| Successful first attempts | 65 |
| Retries | 0 |
| Timeouts | 0 |
| Failures | 0 |
| Stale drafts skipped | 0 |
| Checkpoints with one successful attempt | 65/65 |
| Input tokens | 1,111,280 |
| Cached input tokens | 894,720 |
| Cache-write input tokens | 0 |
| Output tokens | 31,633 |
| Reasoning output tokens | 4,507 |
| Average input tokens/problem | 17,096.62 |
| Average cached input/problem | 13,764.92 |
| Average output tokens/problem | 486.66 |
| Average reasoning output/problem | 69.34 |

Cached input was reported for 57 of 65 calls. Per-problem usage is preserved in each `.checkpoints/<slug>.json` file and summarized by the generator's ignored `report.md`; no usage is unknown because every call completed and emitted usage metadata.

## Validation results

### Record and factual parity

- 65/65 fact files load through the existing factual-input loader.
- 65/65 staged records pass `validate_draft`.
- 65/65 remain `provenance.reviewed: false`.
- Exact protected factual-field parity between `facts_680` and `staged_680`: 65/65.
- Unique slugs and LeetCode numbers: 65/65.
- Difficulty distribution: exactly 13 Easy / 39 Medium / 13 Hard.
- Exactly one canonical primary approach per problem: 65/65.
- All related-problem cards target already-supported baseline slugs, so the cards remain usable before this batch is approved.

### Submission shells

All 260 four-language submission shells passed the available local checks:

| Language | Check | Result |
|---|---|---:|
| Python | `ast.parse` | 65/65 |
| JavaScript | `node --check` | 65/65 |
| Java | `javac` with required `TreeNode` stub | 65/65 |
| C++ | WSL `/usr/bin/g++ -std=c++17` with required `TreeNode` stub | 65/65 |

These are syntax/interface shell checks, not executions of complete solutions.

### Disposable database and API integration

- Fresh migrated disposable database seeded/imported to exactly 680 real problems and 2,720 language templates.
- Pre-import snapshot of all 615 existing problems and owned children matched after import.
- Foreign-key check: clean.
- Initial plan/apply: 65 creates, 0 updates, 0 deletes.
- Repeat plan/apply: 65 unchanged, 0 creates, 0 updates, 0 deletes.
- Problem-analysis routes: 65/65.
- Related-problem routes: 65/65.
- Four-language generation contexts: 260/260.
- Exactly one primary canonical approach resolved for every one of the 680 real problems.
- Representative mocked Policy 9 linked-guidance context: pass; no provider/network call.

### Test suites and build

| Command | Result |
|---|---|
| `py -B -m unittest discover -s tests -p test_catalog_pilot_680.py -v` | PASS, 1 test |
| `py -B -m unittest discover -s tests -v` | PASS, 164 tests in 220.762s |
| `npm test` | PASS, 104 tests across 6 files |
| `npm run build` | PASS |
| `git diff --check` | PASS |

The frontend test command displayed an npm warning because verification supplied an unnecessary `--run` argument; the repository script already runs `vitest run`. The suite itself passed normally.

## Known limitations

- No live Groq or Policy 9 generation was performed, so no generated Full Solution was tested for these 65 problems.
- The 260 templates were syntax/compile checked as submission shells; this does not prove the correctness of future generated solutions.
- Editorial algorithms and complexities were independently reviewed, but this pilot does not execute complete reference solutions against exhaustive cases.
- Official problem content can evolve. The fixed verification timestamp records when these facts were reviewed rather than implying perpetual synchronization.
- Problem 1419 had the source-access limitation described above; no missing detail was invented.

## Paths for review

- Reviewed factual inputs: `backend/catalog/facts_680/`
- Corrected unapproved records: `backend/catalog/staged_680/`
- Original raw drafts: `backend/catalog/drafts/pilot_680/*.json` (ignored)
- Per-call checkpoints and token usage: `backend/catalog/drafts/pilot_680/.checkpoints/` (ignored)
- Generator summary: `backend/catalog/drafts/pilot_680/report.md` (ignored)
- Local review-correction ledger: `backend/catalog/drafts/pilot_680/review_corrections.json` (ignored)
- Focused regression: `backend/tests/test_catalog_pilot_680.py`

## Finalization maintenance after approval

No historical approved-count expectation was changed during this pilot. Finalization will need the same minimal maintenance used by earlier batches:

1. Copy approved records into `catalog/problems/` and change only the approved copies to `provenance.reviewed: true`.
2. Update the approved JSON count from 575 to 640.
3. Ensure historical 50/110/160/225/290/355/420/485/550/615 milestone reconstructions exclude `staged_680` where applicable.
4. Convert the focused 680 regression from test-only approval to approved-copy parity while preserving its reconstruction of the 615 baseline.
5. Back up and snapshot the actual database before importer apply, then require 65 creates and no unintended mutations.

No substantive blocker remains. The batch is ready for explicit approval, but it has not been approved or imported by this pilot.
