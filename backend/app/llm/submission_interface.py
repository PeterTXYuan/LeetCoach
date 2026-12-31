"""Compare catalog submission declarations without interpreting implementation text."""
import ast
import re
from dataclasses import dataclass

from tree_sitter import Language, Node, Parser
import tree_sitter_cpp
import tree_sitter_java
import tree_sitter_javascript

from app.llm.base import StarterOutputDiagnostic

_GRAMMARS = {
    "cpp": Language(tree_sitter_cpp.language()),
    "java": Language(tree_sitter_java.language()),
    "javascript": Language(tree_sitter_javascript.language()),
}


_COMMENTS_LITERALS = re.compile(
    r"(?P<comment>/\*.*?\*/|//[^\n]*)|(?P<literal>\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)",
    re.DOTALL,
)


def masked_source(code: str) -> str:
    # Keep offsets/newlines stable for matching function and loop bodies.
    def mask(match):
        value = "".join("\n" if c == "\n" else " " for c in match.group())
        return ("L" + value[1:]) if match.lastgroup == "literal" else value
    return _COMMENTS_LITERALS.sub(mask, code)


def _reject(reason="CHANGED_SIGNATURE"):
    raise StarterOutputDiagnostic("Invalid submission interface", reason)


def python_methods(tree: ast.Module, template: str, *, strict=False):
    """Return the required direct methods for the starter control-flow checks."""
    expected = [n for n in ast.parse(template).body if isinstance(n, ast.ClassDef)]
    classes = [n for n in tree.body if isinstance(n, ast.ClassDef)]
    if len(expected) != 1 or (strict and len(classes) != 1):
        _reject("CHANGED_CLASS")
    classes = [c for c in classes if c.name == expected[0].name]
    if len(classes) != 1:
        _reject("CHANGED_CLASS")
    want, got = expected[0], classes[0]
    if (got.decorator_list or got.keywords
            or list(map(ast.dump, want.bases)) != list(map(ast.dump, got.bases))):
        _reject("CHANGED_CLASS")
    required = {n.name: n for n in want.body if isinstance(n, ast.FunctionDef)}
    functions = (ast.FunctionDef, ast.AsyncFunctionDef)
    found = [n for n in got.body if isinstance(n, functions)]
    for node in found:
        if node.name == "__init__" and node.name not in required:
            args = node.args
            if (len(args.posonlyargs + args.args) - len(args.defaults) > 1
                    or None in args.kw_defaults):
                _reject()
    methods = []
    for name, original in required.items():
        matches = [n for n in found if n.name == name]
        if len(matches) != 1:
            _reject()
        node = matches[0]
        if (isinstance(node, ast.AsyncFunctionDef) or node.decorator_list
                or ast.dump(node.args) != ast.dump(original.args)
                or (ast.dump(node.returns) if node.returns else None)
                != (ast.dump(original.returns) if original.returns else None)):
            _reject()
        methods.append(node)
    if not methods or any(isinstance(n, (ast.Assign, ast.AnnAssign)) and any(
            isinstance(c, ast.Name) and isinstance(c.ctx, ast.Store) and c.id in required
            for c in ast.walk(n)) for n in got.body):
        _reject()
    if strict and (any(n.name not in required and
                       (not n.name.startswith("_") or n.name.startswith("__")) for n in found)
                   or any(isinstance(n, functions) and not n.name.startswith("_") for n in tree.body)):
        _reject("ADDITIONAL_PUBLIC_ENTRY_POINT")
    return methods


@dataclass(frozen=True)
class Method:
    name: str
    header: tuple[bytes, ...]
    body: Node
    public: bool = True


def _tokens(node: Node):
    # Compare tokens, never concatenated strings (e.g. "int x" vs "intx").
    stack = [node]
    while stack:
        item = stack.pop()
        if item.is_extra or item.type in {"field_initializer_list", "marker_annotation", "annotation"}:
            continue
        if not item.child_count:
            yield item.text
        else:
            stack.extend(reversed(item.children))


def _header(node, body):
    return tuple(token for child in node.children if child.end_byte <= body.start_byte
                 for token in _tokens(child))


def _class_methods(root, language, expected_name):
    cpp = language == "cpp"
    kind = "class_specifier" if cpp else "class_declaration"
    classes = [n for n in root.named_children if n.type == kind]
    if expected_name:
        classes = [c for c in classes if c.child_by_field_name("name")
                   and c.child_by_field_name("name").text == expected_name]
    if len(classes) != 1:
        _reject("CHANGED_CLASS")
    owner = classes[0]
    members = owner.child_by_field_name("body")
    if members is None or not owner.child_by_field_name("name"):
        _reject("CHANGED_CLASS")
    methods = []
    public = False
    for node in members.named_children:
        if node.type == "access_specifier":
            public = node.text == b"public"
        if node.type not in {"function_definition", "method_declaration", "constructor_declaration"}:
            continue
        body = node.child_by_field_name("body")
        if body is None:
            continue
        header = _header(node, body)
        if cpp:
            # Functions returning pointers/references have nested declarators.
            name = node.child_by_field_name("declarator")
            while name and name.child_by_field_name("declarator"):
                name = name.child_by_field_name("declarator")
        else:
            name = node.child_by_field_name("name")
            public = b"public" in header
        if name:
            methods.append(Method(name.text.decode(), header, body, public))
    return owner.child_by_field_name("name").text, _header(owner, members), methods


def _javascript_methods(root):
    methods = []
    for statement in root.named_children:
        if statement.type in {"variable_declaration", "lexical_declaration"}:
            pairs = [(n.child_by_field_name("name"), n.child_by_field_name("value"))
                     for n in statement.named_children if n.type == "variable_declarator"]
        elif statement.type == "expression_statement":
            expr = statement.named_children[0]
            if expr.type != "assignment_expression":
                continue
            pairs = [(expr.child_by_field_name("left"), expr.child_by_field_name("right"))]
        elif statement.type == "function_declaration":
            pairs = [(statement.child_by_field_name("name"), statement)]
        else:
            continue
        for target, fn in pairs:
            if not target:
                continue
            name = b"".join(_tokens(target)).decode()
            if name.endswith(".prototype"):
                _reject()
            if not fn or fn.type not in {"function_expression", "function_declaration"}:
                # A later reassignment must not silently replace a required method.
                if any(m.name == name for m in methods):
                    _reject()
                continue
            body = fn.child_by_field_name("body")
            header = _header(fn, body)
            # First Bad Version takes an API callback and returns the judged function.
            if name == "solution" and b"isBadVersion" in header:
                returned = [n for n in body.named_children if n.type == "return_statement"]
                if len(returned) != 1:
                    _reject()
                values = [child for child in returned[0].named_children if not child.is_extra]
                if len(values) != 1 or values[0].type != "function_expression":
                    _reject()
                inner = values[0]
                header += _header(inner, inner.child_by_field_name("body"))
            methods.append(Method(name, header, body, not name.split(".")[-1].startswith("_")))
    return None, (), methods


def _parse(code, language, expected_name=None):
    root = Parser(_GRAMMARS[language]).parse(code.encode()).root_node
    if root.has_error:
        # Descend through the first error-bearing subtree. Never log node text.
        node = root
        while not (node.is_missing or node.is_error):
            child = next((n for n in node.children if n.has_error), None)
            if child is None:
                break
            node = child
        raise StarterOutputDiagnostic(
            "Invalid submission syntax", "INVALID_SYNTAX",
            category="missing_token" if node.is_missing else "parse_error",
            line=node.start_point.row + 1)
    if language == "javascript":
        return _javascript_methods(root)
    return _class_methods(root, language, expected_name)


def match_methods(code: str, template: str, language: str, *, strict=False):
    """Required methods in template order, followed separately by helpers."""
    class_name, owner, required = _parse(template, language)
    _, actual, methods = _parse(code, language, None if strict else class_name)
    if owner != actual:
        _reject("CHANGED_CLASS")
    if not required:
        _reject()
    matched = []
    for want in required:
        found = [m for m in methods if m.name == want.name]
        if len(found) != 1 or not found[0].public or found[0].header != want.header:
            _reject()
        matched.append(found[0])
    helpers = [m for m in methods if m not in matched]
    # A judge that expects implicit default construction must still be able
    # to instantiate the submission after the author adds a constructor.
    constructors = [m for m in helpers if m.name.encode() == class_name]
    if constructors and not any(m.public and m.header[-2:] == (b"(", b")") for m in constructors):
        _reject()
    if strict and any(m.public for m in helpers):
        _reject("ADDITIONAL_PUBLIC_ENTRY_POINT")
    return matched, helpers


def validate_interface(code: str, template: str, language: str):
    if language == "python":
        try:
            tree = ast.parse(code)
        except (SyntaxError, ValueError, RecursionError) as exc:
            category = "parse_error"
            if isinstance(exc, IndentationError):
                category = "indentation"
            elif isinstance(exc, RecursionError):
                category = "nesting_limit"
            elif isinstance(exc, SyntaxError):
                if "unterminated string" in exc.msg or "unterminated triple-quoted" in exc.msg:
                    category = "unterminated_string"
                elif "never closed" in exc.msg or "unmatched" in exc.msg or "does not match" in exc.msg:
                    category = "delimiter"
            raise StarterOutputDiagnostic("Invalid Python syntax", "INVALID_SYNTAX",
                                          category=category, line=getattr(exc, "lineno", None)) from None
        python_methods(tree, template)
        return []
    return match_methods(code, template, language)[0]
