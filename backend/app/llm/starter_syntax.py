"""In-process checks only. validate_interface already parses all four languages."""
import ast
import re


def check_syntax(code: str, language: str, *, slug: str = "") -> dict:
    if language == "python":
        try: ast.parse(code)
        except (SyntaxError, ValueError, RecursionError): return {"status": "FAIL", "summary": "Python syntax error"}
        return {"status": "PASS", "summary": "Python AST parses"}
    # Compilers can read includes while parsing. Only ordinary standard headers
    # are allowed; no arbitrary local includes, macros or annotation processors.
    if language == "cpp" and any(not re.fullmatch(r"\s*#\s*include\s*<[a-z_]+(?:/[a-z_+.]+)?>\s*", line)
                                  for line in code.splitlines() if line.lstrip().startswith("#")):
        return {"status": "FAIL", "summary": "Unsupported preprocessor directive"}
    return {"status": "NOT_RUN",
            "summary": "Parsed structurally only. External syntax and compiler checks are disabled."}
