# Alpha linked guidance diagnostics and offline replay

## What the live trial established

The deployed version at `3d3b028` received a complete Groq response and rejected the linked bundle with `INVALID_SYNTAX`. It accounted for 731 input and 1,560 completion tokens. Production retained neither the source nor a parser location. The failing stage and the original line cannot be recovered. This investigation used only offline inputs.

## Changes for review

- A rejected source now identifies the first failing output, language, a fixed error category when applicable and a one-based line where available. The line refers to the trimmed source being validated. Tree-sitter identifies its first error or missing token, which can be just after the actual mistake. A preprocessor policy rejection is distinguishable from a parser failure. Neither the parser message nor source is logged. The extension receives the existing error schema.
- Each linked prompt adds guidance specific to the requested language. Python needs an indented statement inside each unfinished block, exact annotations and names, no duplicate judge types and a stack for depth-sensitive traversal. Java must avoid unreachable statements after throws. JavaScript must preserve declarations and avoid a newline after return. C++ must preserve access and qualifiers and terminate classes correctly. All four prompts ask for exactly one layer of JSON escaping.
- Some archived responses encoded line breaks and quotes twice. Only after a parser failure, the backend can decode one extra JSON layer when **all four** source fields are single-line, have multiple encoded newlines, and round-trip exactly through JSON. It leaves explanations alone and validates every output again. Normal source is never rewritten. No provider retry is involved. The request log marks this path with `extraJsonLayer=true`, independently of acceptance.
- Unambiguous leading byte-order marks are tolerated. Duplicate JSON keys, NULs, unpaired surrogates, malformed code, incompatible declarations and explicit full-answer stubs remain failures. No indentation, missing expressions, braces or signatures are inferred.
- Two reproduced false positives were corrected. A trailing comment on an otherwise permitted C++ include can explain the header. A comment following the JavaScript function returned in First Bad Version no longer replaces that function during the interface check.

A synthetic diagnostic looks like this.

```text
Linked guidance rejected reason=INVALID_SYNTAX language=python output=level2 syntaxCategory=delimiter sourceLine=3
```

## Archived evidence

The [paired replay](alpha_python_replay_investigation.md) establishes that all five Python rejections below use stale declarations. With generation-era templates, the proposed validator accepts 40/40 archived bundles, including 10/10 Python. The following table measures compatibility with the current release.

The same 40 local Policy 9 fixtures from `backend/evaluation_runs/catalog_40_policy9_live/` and `catalog_40_policy9_phase2/` were replayed against the current immutable catalog using the committed validator and the proposed validator. This measures acceptance of existing responses. It cannot predict the success rate of the revised prompt.

| Language | Before | After | Accepted source checks |
|---|---:|---:|---|
| Python | 4/10 | 5/10 | 20/20 AST parses |
| Java | 8/10 | 10/10 | 40/40 javac checks |
| JavaScript | 10/10 | 10/10 | 40/40 Node syntax checks |
| C++ | 8/10 | 10/10 | 40/40 g++ syntax checks |
| **Total** | **30/40** | **35/40** | **140/140** |

Six bundles had the extra encoding. House Robber, Time Based Key-Value Store, Two Sum II, Valid Parentheses and Container With Most Water recovered. Reverse Linked List decoded but still used a different annotation. The other four rejections were Two Sum, Group Anagrams and 3Sum using `List` instead of the catalog's `list`, and Min Stack using `val` instead of `value`. These are differences from current templates. They do not establish algorithm errors. Exact public declaration checks remain in place.

## Budget and release

Re-measured the 7,000 release message pairs offline using `o200k_harmony` and the [previous audit procedure](alpha_groq_preparation.md#offline-input-audit). Maximum message content was 1,050 tokens for hints, 1,217 for Python, 1,184 for Java, 1,241 for JavaScript and 1,203 for C++. The 2,000-token reservation leaves 759 for framing at the largest measured input. The separate byte guard peaked at 6,164 against 8,000. The new prompt SHA-256 is `40d3b9447a0ccc5ba2086169cb29b6330e3ad9d4ccb3a81ea686702a127c5a6b`. This is a build check, never a replacement for the Render catalog or ledger fingerprint.

The local Linux release build verified 1,005 problems, 1,400 approaches and 4,020 templates. The packaged API was exercised offline with network connections blocked, a disposable ledger and mocked SDK responses. It accepted an archived double-encoded bundle, rejected a malformed second level, blocked a third request, and settled two reservations with zero pending. A separate mock containing a mix of encoded and normal fields failed as intended. Logs and the error response were checked for source and credential leakage.

## Regression results

- Backend suite, 214 tests. Linux passed 209, including the opt-in disposable PostgreSQL integration tests. The five Windows-to-WSL sandbox cases skipped on Linux all passed separately from Windows. The test release database had the same hash before and after.
- Frontend suite, 170 tests in 11 files passed. Both the normal and hosted beta production builds succeeded in temporary directories.
- The new cases exercise each of the four output positions, all four languages, diagnostic redaction, rejection of malformed JSON and invalid characters, inconsistent or repeatedly escaped source, preservation of literal escapes, and strict failure after decoding.

## Limits

The validator replay used no live inference or generated answer execution. A separate [Python investigation](alpha_python_replay_investigation.md) tested archived answers in offline isolation and reproduced a recursion-depth failure. Syntax checks cannot establish algorithm correctness. Hosted execution stays disabled. Compiler checks remain offline. The deployed service, paused Neon ledger, trial limits, UI, saved guidance, answer disclosure, model and Policy 9 contract were left untouched. Assess the new prompt only in a separately approved future trial.
