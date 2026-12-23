# Pre-launch core correctness · P0-03 and P0-04

16 December 2026 · Catalog frozen at 1,005 · Pending PM review

## Result

The separate release database at `backend/release/leetcoach-1005.db` matches all 1,005 source records. All 4,020 body-change probes reached syntax checking. Another 4,020 probes with incompatible declarations were rejected at the interface check. The release file is local and Git-ignored. Rebuild it from source on each machine.

The existing development database remains in place. No UI, schema, policy version, generation prompt, cache contract, model request count or deployment changed. This work addresses the two correctness gates in the [launch audit](launch_readiness_audit.md). Other public beta gates remain open.

## P0-03 · Reconcile source and build cleanly

The legacy seed and JSON importer own disjoint sets of problems. Earlier imports preserved existing rows and IDs, including stale legacy content. A repeat JSON plan compares only its input records, so it could report 965 unchanged while missing all 16 differences. The checked-in [legacy approaches](../backend/app/stable_data.py) and [verified facts](../backend/app/verified_problem_specs.py) already contained the corrections. The release build applied those sources from scratch.

### Development versus release

Compared read-only by slug, language and canonical approach key. Rows overlap across categories.

| Difference | Affected records |
| --- | --- |
| 16 template declarations across 13 problems | Python for Two Sum, Contains Duplicate, Group Anagrams, Two Sum II, 3Sum, Best Time to Buy and Sell Stock, Min Stack, Daily Temperatures, Binary Search, Search in Rotated Sorted Array, Reverse Linked List, Merge Two Sorted Lists and Maximum Depth of Binary Tree. Min Stack also differed in Java, JavaScript and C++. |
| Nine recognition quotes | Both approaches for Valid Anagram and 3Sum, plus Best Time to Buy and Sell Stock, Longest Repeating Character Replacement, Daily Temperatures, Search in Rotated Sorted Array and Climbing Stairs |
| Three teaching-only names and summaries | Min Stack's scan-for-minimum and the linear scans for Binary Search and Search in Rotated Sorted Array. Canonical keys retained. |
| Example and optional follow-up | Group Anagrams now has the closing bracket in `[["a"]]`. Reverse Linked List includes the optional iterative and recursive follow-up. |

**Separate source correction.** [LeetCode 1830](https://leetcode.com/problems/minimum-number-of-operations-to-make-string-sorted/) selects the rightmost descent. The suffix following the pivot is **nondecreasing**. Swap the pivot with the rightmost smaller letter in that suffix, then reverse the suffix. The former “nonincreasing” wording left `cba` without a pivot. Updated the [task facts](../backend/catalog/facts_1005/minimum-number-of-operations-to-make-string-sorted.json), [staged description](../backend/catalog/staged_1005/minimum-number-of-operations-to-make-string-sorted.json) and [approved description](../backend/catalog/problems/minimum-number-of-operations-to-make-string-sorted.json). The lexicographic-rank approach, examples, approval state and raw generation artifacts were preserved. The historical fingerprint for this input now represents the earlier facts. A direct simulation checks both stored examples, including repeated letters. The corrected description reaches the hint context and all four language contexts.

The development database therefore differs from the new source on **17** real records including #1830. Its two synthetic rows remain intact. The release file contains neither synthetic slug. The application still targets the configured development database until explicitly pointed elsewhere. Do not compare internal row IDs between independently built databases. Public identity uses slug and canonical approach key.

### Reproduction and verification

Use Python 3.11+ with the backend requirements. From `backend/` choose a new destination on a filesystem supporting hard links.

```bash
python -m pip install -r requirements.txt
python -B -m app.release_catalog
python -B -m app.release_catalog --output release/leetcoach-1005-check.db
```

[release_catalog.py](../backend/app/release_catalog.py) guards existing and configured DB paths, migrates a private temporary SQLite file through the explicit Alembic connection, runs `seed_data`, loads and plans the approved batch, and calls `apply_catalog` only on the isolated engine. A read-only combined plan uses the existing importer comparison on both groups. Verification checks membership, ordered facts, templates, approaches, steps, signals, related cards, one primary per problem, context assembly and SQLite integrity before exposing a file with a no-overwrite hard link. No JSON-only plan can replace the combined check.

| Release evidence | Result |
| --- | --- |
| Revision and initial import | `0003`, 40 legacy + 965 creates, zero updates or child deletions |
| Source comparison | 1,005/1,005 unchanged, exact slug set, zero unexplained differences |
| JSON-only repeat plan | 965 unchanged, zero creates, updates or child deletions |
| Problems / approaches / primary language contexts | 1,005 / 1,400 / 4,020. One primary each, 1,005 templates per language |
| Other release rows | 1,400 signal sets, 4,034 bullets, 995 related cards, 3,073 constraints and 2,406 examples |
| SQLite | Integrity ok, no foreign-key violations |
| Read-only FastAPI TestClient sweep | 1,005 analysis and 1,005 related GETs returned 200 with matching slugs. The two synthetic analysis routes returned 404. |
| Repeat build | Two fresh builds were byte-identical on this machine. Source parity is the portable criterion across SQLite versions. |

- Release `backend/release/leetcoach-1005.db` SHA-256 is `858c1e3f47ebd7d05ed02ddbb64f12c0a000c731369f3dfded83ac8e1ffc561c`.
- Development `backend/leetcoach.db` SHA-256 before and after is `5ffa228895e10480eaa70d7589635f2db0384ba38dbbf7f90c10f2c1af7c0638`. Its 1,007 physical rows were left untouched.

## P0-04 · Compare declarations

The old gate required every template line containing an opening parenthesis to occur once in each output. Java and C++ template exceptions, constructor initializers and commented judge API examples became mandatory. Removing the exception from an otherwise unchanged declaration could reject the entire linked bundle before syntax checking.

[submission_interface.py](../backend/app/llm/submission_interface.py) now uses Python AST and Tree-sitter Java, JavaScript and C++ grammars. A grammar can distinguish nested declarations, call sites, strings and comments without running a compiler or executing a program. Four Python packages were pinned in [requirements.txt](../backend/requirements.txt) and installed into the active Python 3.13 environment. Existing environments need the updated requirements.

- The gate matches the expected owner and direct methods, visibility, constructors, class bases, parameter order and names, types, return declarations, references and qualifiers where present. It rejects missing or duplicate required methods. Helper bodies, comments and C++ initializer lists do not define the contract.
- JavaScript checks declared targets and prototype owners, including both entry points for Codec-style problems and the returned function for First Bad Version. Python checks synchronous methods and annotations structurally.
- [Linked guidance](../backend/app/llm/linked_guidance.py) checks all four outputs. [Starter diagnostics](../backend/app/llm/starter_batch.py) use parsed method spans and actual method counts. Independent starter and solution checks share the same declaration logic. A body can pass the interface gate and still fail syntax or receive teaching warnings. The policy's existing separation of hard errors and soft warnings remains.
- [Judge declarations](../backend/app/llm/judge_stubs.py) extend the existing [syntax checker](../backend/app/llm/starter_syntax.py) with compile-only APIs scoped to the problem, including distinct Node shapes, MountainArray, VersionControl, Master, GuessGame, NestedInteger, Iterator, CustomFunction and rand7. They provide no judge execution. No new host execution fallback was added.

## Regression evidence

| Check | Outcome |
| --- | --- |
| [All-shell mutation test](../backend/tests/test_submission_interface.py) | 4,020/4,020 compatible edits passed the real interface gate, including the 892 Java and 892 C++ original throw replacements. 4,020/4,020 deliberately renamed owners or methods were rejected. The syntax checker was mocked for this sweep because `return 0;` is intentionally type-agnostic. |
| Focused interface tests | Six tests passed. Cases include wrong visibility, types, argument order, missing methods, nested decoys, comment and string lookalikes, overloads, constructors, C++ const and reference changes, private helpers, multiline declarations, JS prototypes and the two-function factory. |
| Compiler checks | 17/17 special-interface cases passed javac, and all 17 compiled together in separate namespaces with WSL g++ C++17 syntax-only. Clone Graph used a graph-specific field probe. A graph access under the random-list stub correctly failed Java type checking. Native Windows g++ was unavailable. |
| [Release regression](../backend/tests/test_release_catalog.py) | Builds a temporary release, refuses overwrite and demonstrates that a damaged legacy example fails combined parity even while the JSON plan remains unchanged. The First Bad Version Java endpoint test mocks only the provider and supplies an isolated DB session, exercising the actual linked validator and judge declarations. Verification is NOT_RUN for that fixture. |
| Backend suite | 176/176 passed in 380.756 seconds using a disposable copy of the verified release. A separate 50/50 targeted run passed with the final changes, including Java compiler filename handling for misleading public-class comments and the full negative probe sweep. These counts overlap. |
| Frontend | Production build passed. All 104 tests passed on two standalone reruns. The first run alongside other work failed a workspace remount assertion at `tests/workspaces.test.tsx:446`. That test reads the button synchronously after switching back while analysis loads asynchronously. Timing is a possible cause. No frontend code or assertion changed. |
| Tooling | `pip check` found no broken requirements. `git diff --check` passed. |

For a repeat backend run, first build the release above. From the repository root in PowerShell, point a fresh shell at a disposable copy. These commands do not run the live evaluation harness.

```powershell
$copy = Join-Path ([IO.Path]::GetTempPath()) ("leetcoach-" + [guid]::NewGuid() + ".db")
Copy-Item -LiteralPath backend/release/leetcoach-1005.db -Destination $copy
$env:LEETCOACH_DATABASE_URL = "sqlite:///" + $copy.Replace('\', '/')
$env:LEETCOACH_LLM_PROVIDER = "mock"
py -B -m unittest discover -s backend/tests
npm.cmd test
npm.cmd run build
```

Close that test shell afterward. The suite uses its own migrated fixtures for most tests. Some evaluation tests also read the globally configured database. An initial empty in-memory override failed three tests with `no such table: problems`. The complete rerun used a temporary copy of the release, deleted on exit. The evaluation tests exercise simulated live-mode paths with fake clients. No live Groq calls were made.

## Limits and follow-up

- A matching declaration does not guarantee algorithmic correctness, safe termination or progressive teaching quality. No new live solution evaluation was performed. Correctness fixture failures remain warnings under Policy 9. Runtime quarantine, isolation and cost limits are separate gates.
- The declaration rules target the current catalog conventions. They preserve parameter names and annotation/type forms. Equivalent rewrites such as aliases, alternative JS export conventions and out-of-class C++ definitions may still need explicit support. Judge declarations provide a limited compile environment and do not certify exact parity with every current official editor.
- The native parser dependencies require compatible wheels or a supported build toolchain. This environment used Windows Python 3.13. Linux packaging and sandbox qualification remain separate work. If a compiler is missing online, the existing syntax warning still applies.
- A future testing cleanup should isolate evaluation sessions from the default engine and investigate the frontend remount timing. Revisit content rights, production service safeguards and Store readiness before distribution. No deployment, catalog growth, Git commit or push occurred.
