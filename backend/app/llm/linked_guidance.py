"""Policy 9: validate one progressively completed implementation as a unit."""
import ast
import json
import re
from typing import Any

from app.llm.base import StarterOutputDiagnostic
from app.llm.starter_batch import LEVEL_KEYS, validate_level, masked_source
from app.llm.starter_diagnostics import observe
from app.llm.starter_syntax import check_syntax
from app.llm.submission_interface import validate_interface


_INVALID_CHARACTER = re.compile(r"[\x00\ud800-\udfff]")


WARNING_MESSAGES = {
    "NO_USEFUL_SETUP": "This is a very minimal starting point; add setup as you work.",
    "UNSAFE_UNFINISHED_LOOP": "An unfinished loop may not stop or may return an incomplete result. Review it before running.",
    "SILENT_UNFINISHED_METHOD": "A TODO path may finish without doing the requested work. Review it before running.",
    "MISSING_UNFINISHED_PLACEHOLDER": "This starter may not clearly stop at unfinished logic. Review its TODOs before running.",
    "MISSING_MEANINGFUL_TODO": "The comments may not clearly identify the unfinished step.",
    "APPARENT_COMPLETE_SOLUTION": "This starter may reveal more of the answer than intended.",
    "COMMENTED_OUT_ALGORITHM": "Comments may give away executable answer steps.",
    "ALGORITHM_RECIPE_IN_COMMENTS": "Comments may give away too much of the algorithm.",
    "APPROACH_CONTRADICTION": "This level may not follow the selected approach.",
    "UNREACHABLE_PLACEHOLDER": "An unfinished TODO may never be reached when this code runs.",
    "UNREACHABLE_TODO": "A TODO appears after a stopping statement and may never be reached.",
    "INVALID_SYNTAX": "A structural check found possible syntax trouble. Review this code before running it.",
    "INCOMPATIBLE_LEVEL_DESIGN": "This stage may change or omit setup from the previous stage.",
    "INVALID_LEVEL_PROGRESSION": "This stage may not add useful structure over the previous one.",
}


def _warning(scope: str, code: str, message: str | None = None) -> dict[str, str]:
    return {"scope": scope, "code": code,
            "message": message or WARNING_MESSAGES.get(code, "Review this generated code before running it.")}


def _submission_code(value: Any, template: str, language: str, scope: str,
                     warnings: list[dict[str, str]], *, max_length: int, slug: str = "") -> str:
    """Only malformed, wrong-entry-point, or demonstrably invalid code blocks the response."""
    if not isinstance(value, str) or not value.strip() or len(value) > max_length or "```" in value:
        raise StarterOutputDiagnostic("Invalid linked guidance source", "INVALID_STRUCTURE", scope=scope)
    code = value.removeprefix("\ufeff").strip()
    if invalid := _INVALID_CHARACTER.search(code):
        raise StarterOutputDiagnostic("Invalid source characters", "INVALID_SYNTAX",
                                      scope=scope, category="invalid_character",
                                      line=code.count("\n", 0, invalid.start()) + 1)
    try:
        methods = validate_interface(code, template, language)
    except StarterOutputDiagnostic as exc:
        exc.scope = scope
        raise
    if scope == "solution" and _has_explicit_stub(code, language, methods):
        raise StarterOutputDiagnostic("Full solution contains an explicit stub", "UNFINISHED_SOLUTION", scope=scope)
    syntax = check_syntax(code, language, slug=slug)
    if syntax["status"] == "FAIL":
        raise StarterOutputDiagnostic("Invalid linked guidance syntax", "INVALID_SYNTAX", scope=scope,
                                      category=syntax.get("category", "parse_error"), line=syntax.get("line"))
    if syntax["status"] == "NOT_RUN":
        warnings.append(_warning(scope, "SYNTAX_NOT_CHECKED", syntax["summary"]))
    return code


def _has_explicit_stub(code: str, language: str, methods: list) -> bool:
    """Block concrete unfinished bodies. Comments and ambiguous paths stay advisory."""
    if language == "python":
        for node in ast.walk(ast.parse(code)):
            if isinstance(node, ast.Raise):
                error = node.exc.func if isinstance(node.exc, ast.Call) else node.exc
                if isinstance(error, ast.Name) and error.id == "NotImplementedError":
                    return True
            if isinstance(node, ast.FunctionDef) and node.name != "__init__" and all(
                isinstance(stmt, ast.Pass) or isinstance(stmt, ast.Expr)
                and isinstance(stmt.value, ast.Constant)
                and (stmt.value.value is Ellipsis or isinstance(stmt.value.value, str))
                for stmt in node.body
            ):
                return True
        return False
    for method in methods:
        body = method.body.text.decode()
        active = masked_source(body)
        constructor = (method.body.parent.type == "constructor_declaration"
                       or language == "cpp" and method.header[0] == method.name.encode()
                       or language == "javascript" and any(
                           other.name.startswith(method.name + ".prototype.") for other in methods))
        if not constructor and not active.strip("{} \t\r\n;"):
            return True
        for match in re.finditer(r"\bthrow\b[^;]*", active):
            statement = body[match.start():match.end()]
            if re.search(r"\b(?:UnsupportedOperationException|NotImplementedError)\b", match.group()) or re.search(
                r"""["'`]\s*(?:not\s*implemented|todo|implement|complete|unfinished|placeholder|stub)\b""",
                statement, re.I
            ):
                return True
    return False


def _working_lines(code: str, language: str) -> set[str]:
    """Concrete setup and state updates worth retaining; ignore scaffolding placeholders."""
    if language == "python":
        # Task descriptions can contain expressions like nums[i] + nums[j] == target.
        # Removing a docstring in the next level does not discard working logic.
        source_lines = code.splitlines()
        for node in ast.walk(ast.parse(code)):
            if (isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)
                    and isinstance(node.value.value, str)):
                for line_no in range(node.lineno - 1, node.end_lineno):
                    source_lines[line_no] = ""
    else:
        source_lines = masked_source(code).splitlines()
    lines = set()
    for raw in source_lines:
        line = raw.strip().rstrip(";{").strip()
        if not line or re.search(r"\b(TODO|throw|raise|pass|class|import|include)\b", line, re.I):
            continue
        if re.fullmatch(r"return\s*(?:\[\s*\]|\{\s*\}|None|null)?", line):
            continue
        if line in ("}", ")") or line.startswith(("//", "#", "*")):
            continue
        if not ("=" in line or re.search(r"\b(?:for|while|return)\b|\.\w+\s*\(|\+\+|--", line)):
            continue
        lines.add(re.sub(r"\s+", "", line))
    return lines


def _design_names(code: str, language: str) -> set[str]:
    if language == "python":
        tree = ast.parse(code)
        names = set()
        for node in ast.walk(tree):
            if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
                for target in (node.targets if isinstance(node, ast.Assign) else [node.target]):
                    names.update(item.id for item in ast.walk(target) if isinstance(item, ast.Name) and
                                 not item.id.startswith("_") and len(item.id) > 2)
                    names.update(item.attr for item in ast.walk(target) if isinstance(item, ast.Attribute))
        return names
    source = masked_source(code)
    return set(re.findall(r"\b(?:this\.)?([A-Za-z_]\w{2,})\s*(?==|(?:\[.*?\])?\s*=)", source))


def _decode_extra_json_layer(raw: dict) -> dict | None:
    """Some batches encode all four source strings twice. Never unescape fragments."""
    if not isinstance(raw.get("solution"), dict):
        return None
    decoded = {}
    for field in (*LEVEL_KEYS, "solution"):
        value = raw["solution"].get("code") if field == "solution" else raw.get(field)
        if (not isinstance(value, str) or len(value) > (30000 if field == "solution" else 20000)
                or "\n" in value or "\r" in value or value.count("\\n") < 2):
            return None
        try:
            code = json.loads('"' + value + '"')
        except ValueError:
            return None
        if (not isinstance(code, str) or code.count("\n") < 2
                or json.dumps(code, ensure_ascii=False)[1:-1] != value):
            return None
        decoded[field] = code
    return {**raw, **decoded, "solution": {**raw["solution"], "code": decoded["solution"]}}


def validate_linked_bundle(raw: Any, context: dict, language: str) -> dict:
    try:
        return _validate_linked_bundle(raw, context, language)
    except StarterOutputDiagnostic as exc:
        if exc.reason != "INVALID_SYNTAX" or exc.category != "parse_error":
            raise
        decoded = _decode_extra_json_layer(raw)
        if decoded is None:
            raise
    # One local decoding pass only. Every normal rejection still applies.
    observe({"kind": "linked_decoding"})
    return _validate_linked_bundle(decoded, context, language)


def _validate_linked_bundle(raw: Any, context: dict, language: str) -> dict:
    if not isinstance(raw, dict):
        raise StarterOutputDiagnostic("Invalid linked guidance fields", "INVALID_BATCH_FIELDS", "parsing")
    for key in (*LEVEL_KEYS, "solution"):
        if key not in raw:
            raise StarterOutputDiagnostic("Missing linked guidance field", "INVALID_BATCH_FIELDS",
                                          "parsing", scope=key)
    template = context["problem"]["submissionTemplate"]["code"]
    warnings: list[dict[str, str]] = []
    slug = context["problem"]["slug"]
    starters = {}
    for index, key in enumerate(LEVEL_KEYS, 1):
        code = _submission_code(raw[key], template, language, key, warnings, max_length=20000, slug=slug)
        starters[key] = code
        try:
            # A minimal kickstart may have only a signature and an explicit stop.
            # Still check reachable placeholders, loops and answer leaks.
            validate_level(code, context, language, index, require_todo=index != 1)
        except StarterOutputDiagnostic as exc:
            warnings.append(_warning(key, exc.reason))

    source = raw["solution"]
    if not isinstance(source, dict) or any(
        not isinstance(source.get(field), str) or not source[field].strip() or len(source[field]) > limit
        or (field != "code" and _INVALID_CHARACTER.search(source[field]))
        for field, limit in (("code", 30000), ("explanation", 5000),
                             ("timeComplexity", 500), ("spaceComplexity", 500))
    ):
        raise StarterOutputDiagnostic("Invalid linked answer fields", "INVALID_FULL_SOLUTION", scope="solution")
    solution = {field: source[field].strip() for field in
                ("code", "explanation", "timeComplexity", "spaceComplexity")}
    solution["code"] = _submission_code(solution["code"], template, language, "solution",
                                        warnings, max_length=30000, slug=slug)
    if (re.search(r"\b(?:TODO|FIXME|NotImplementedError|UnsupportedOperationException|NotImplemented|placeholder)\b",
                  solution["code"], re.I)
        or re.search(r"(?m)^\s*(?:pass|\.\.\.)\s*(?:#.*)?$", solution["code"])
        or re.search(r"\b(?:throw|raise)\b[^\n]*(?:not\s+implemented|implement|complete|pending|todo|stub)",
                     solution["code"], re.I)):
        warnings.append(_warning("solution", "INCOMPLETE_FULL_SOLUTION",
                                 "The full answer appears to contain unfinished logic. Review or regenerate it."))
    if context["problem"]["slug"] == "two-sum" and re.search(
        r"\breturn\s*(?:\[\s*\]|\{\s*\}|new\s+int\s*\[\s*\]\s*\{\s*\})\s*;?", solution["code"]
    ):
        warnings.append(_warning("solution", "POSSIBLE_EMPTY_ANSWER",
                                 "This answer may return an empty result despite the guaranteed solution."))
    versions = [starters[key] for key in LEVEL_KEYS] + [solution["code"]]
    designs = [_design_names(code, language) for code in versions]
    for index, (earlier, later, old_names, new_names) in enumerate(zip(
        versions, versions[1:], designs, designs[1:]
    )):
        scope = (*LEVEL_KEYS, "solution")[index + 1]
        important = old_names - {"self", "nums", "target", "head"}
        if not important <= new_names:
            warnings.append(_warning(scope, "INCOMPATIBLE_LEVEL_DESIGN"))
        working = _working_lines(earlier, language)
        later_working = _working_lines(later, language)
        if working and len(working & later_working) < max(1, (3 * len(working) + 4) // 5):
            warnings.append(_warning(scope, "INCOMPATIBLE_LEVEL_DESIGN"))
        if index < 2 and not later_working - working:
            warnings.append(_warning(scope, "INVALID_LEVEL_PROGRESSION"))
    if len(set(starters.values())) != 3:
        warnings.append(_warning("bundle", "INVALID_LEVEL_PROGRESSION",
                                 "Two starter levels are identical. Try regenerating for more progression."))
    if context["problem"]["slug"] == "min-stack" and not re.search(
        r"\b(?:this\.|self\.)?(?:pairs|values|stack|minimums|min_stack)\s*=",
        masked_source(starters["level1"]) if language != "python" else starters["level1"]
    ):
        warnings.append(_warning("level1", "INCOMPATIBLE_LEVEL_DESIGN",
                                 "This level does not set up the stack used by later levels."))
    unique = list({(warning["scope"], warning["code"]): warning for warning in warnings}.values())
    return {**starters, "solution": solution, "warnings": unique}


def check_linked_correctness(slug: str, language: str, code: str) -> dict:
    """API verification boundary. Only offline evaluation has access to a runner."""
    return {"status": "NOT_RUN", "summary": "Execution checks are disabled on the API server."}
