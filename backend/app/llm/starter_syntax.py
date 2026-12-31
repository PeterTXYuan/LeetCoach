"""In-process checks only. validate_interface already parses all four languages."""
import ast
import re


_HEADER = re.compile(r"\s*#\s*include\s*<[a-z_]+(?:/[a-z_+.]+)?>\s*")


def check_syntax(code: str, language: str, *, slug: str = "") -> dict:
    if language == "python":
        try: ast.parse(code)
        except (SyntaxError, ValueError, RecursionError): return {"status": "FAIL", "summary": "Python syntax error"}
        return {"status": "PASS", "summary": "Python AST parses"}
    # Compilers can read includes while parsing. Only ordinary standard headers
    # are allowed; no arbitrary local includes, macros or annotation processors.
    if language == "cpp":
        for number, line in enumerate(code.splitlines(), 1):
            if not line.lstrip().startswith("#"):
                continue
            # A trailing explanation is harmless. Never allow additional tokens,
            # continued directives, quoted paths or macros through the comment rule.
            header = _HEADER.match(line)
            if header and not line.rstrip().endswith("\\"):
                tail = line[header.end():]
                if not tail or tail.startswith("//") or (
                        tail.startswith("/*") and tail.find("*/", 2) == len(tail.rstrip()) - 2):
                    continue
            return {"status": "FAIL", "summary": "Unsupported preprocessor directive",
                    "category": "preprocessor", "line": number}
    return {"status": "NOT_RUN",
            "summary": "Parsed structurally only. External syntax and compiler checks are disabled."}
