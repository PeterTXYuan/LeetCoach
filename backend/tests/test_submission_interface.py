"""Offline contract checks. No provider or generated program is invoked."""
import ast
from collections import Counter
import re
import shutil
import unittest
from unittest.mock import patch

from db_test_support import BACKEND_DIR
from app.catalog_import import load_catalog
from app.llm.base import StarterOutputDiagnostic
from app.llm.linked_guidance import _submission_code, validate_linked_bundle
from evaluation.offline_checks import check_syntax
from app.llm.submission_interface import validate_interface
from app.stable_data import CURATED_PROBLEM_SPECS


def body_probe(template, language):
    if language == "python":
        tree = ast.parse(template)
        # Some judge API descriptions use a module-level string instead of #.
        tree.body = [node for node in tree.body if not isinstance(node, ast.Expr)]
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                node.body = [ast.parse("return 0").body[0]]
        return ast.unparse(tree)
    code = re.sub(r"/\*.*?\*/|//[^\n]*", "", template, flags=re.S)
    if language == "javascript":
        # Preserve the callback returned by First Bad Version.
        return re.sub(r"(function\s*\([^)]*\)\s*\{)", r"\1 let probe = 1;", code)
    # Repeat the original audit mutation, including single-line methods.
    code, count = re.subn(
        r'throw (?:new UnsupportedOperationException\(\)|runtime_error\("not implemented"\));',
        "return 0;", code)
    if not count:
        code = re.sub(r"(\)\s*(?:const\s*)?\{)", r"\1 int probe = 1;", code)
    return code


class SubmissionInterfaceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        approved = load_catalog(BACKEND_DIR / "catalog" / "problems")
        cls.specs = {**CURATED_PROBLEM_SPECS, **approved["specs"]}

    def template(self, slug, language):
        return self.specs[slug]["submissionTemplates"][language]

    def test_every_catalog_body_and_comment_mutation_reaches_syntax_check(self):
        # The probe intentionally ignores return type semantics. The only test double
        # here is the downstream compiler, never the interface comparison.
        counts = Counter()
        throws = Counter()
        with patch("app.llm.linked_guidance.check_syntax", return_value={"status": "PASS"}) as check:
            for slug, spec in self.specs.items():
                for lang, template in spec["submissionTemplates"].items():
                    with self.subTest(slug=slug, language=lang):
                        code = body_probe(template, lang)
                        self.assertNotEqual(code.strip(), template.strip())
                        if "throw " in template:
                            throws[lang] += 1
                            self.assertNotIn("throw ", code)
                        # Retain the exact original throw-only probe at the interface gate.
                        # A complete answer must also fill the remaining void method bodies.
                        validate_interface(code, template, lang)
                        if lang in ("java", "cpp"):
                            code = re.sub(r"(\bvoid\s+\w+\s*\([^)]*\)\s*\{)\s*}",
                                          r"\1 int probe = 1; }", code)
                        _submission_code(code, template, lang, "solution", [], max_length=30000, slug=slug)
                        # Rename the real declaration in the comment-free probe.
                        # A comment can itself contain a judge API declaration.
                        keyword = {"python": "def", "javascript": "var"}.get(lang, "class")
                        changed = re.sub(rf"\b{keyword}\s+\w+", f"{keyword} WrongEntry", code, count=1)
                        self.assertNotEqual(changed, code)
                        with self.assertRaises(StarterOutputDiagnostic) as error:
                            _submission_code(changed, template, lang, "solution", [], max_length=30000, slug=slug)
                        self.assertIn(error.exception.reason, {"CHANGED_CLASS", "CHANGED_SIGNATURE"})
                        counts[lang] += 1
            self.assertEqual(check.call_count, 4020)
        self.assertEqual(counts, dict.fromkeys(["java", "cpp", "python", "javascript"], 1005))
        self.assertEqual(throws, {"java": 892, "cpp": 892})

    def test_incompatible_or_spoofed_declarations_are_rejected_without_a_compiler(self):
        cases = [
            ("python", "min-stack", "__init__(self)", "__init__(self, x)"),
            ("python", "min-stack", "def top", "async def top"),
            ("python", "min-stack", "value: int", "value: str"),
            ("python", "min-stack", "class MinStack", "class Another"),
            ("python", "first-bad-version", "class Solution:", "class Solution:\n    def __init__(self, n): pass"),
            ("python", "min-stack", "def top(self) -> int:", "# def top(self) -> int:\n    def other(self):"),
            ("java", "first-bad-version", " extends VersionControl", ""),
            ("java", "first-bad-version", "public int", "public Solution(int x) {} public int"),
            ("java", "first-bad-version", "public int", "private int"),
            ("java", "first-bad-version", "int firstBadVersion", "long firstBadVersion"),
            ("java", "min-stack", "public MinStack()", "public MinStack(int x)"),
            ("java", "min-stack", "public int top()", "/* public int top() */ public int other()"),
            ("java", "min-stack", "public int top()", "private class Inner { public int top() {return 1;} } public int other()"),
            ("java", "min-stack", "public int top()", "public int top() {return 1;} public int top()"),
            ("cpp", "peeking-iterator", "hasNext() const", "hasNext()"),
            ("cpp", "peeking-iterator", "public Iterator", "private Iterator"),
            ("cpp", "clone-graph", "Node* node", "Node node"),
            ("cpp", "clone-graph", "public:", "public: Solution(int i) {}"),
            ("cpp", "find-in-mountain-array", "MountainArray &", "MountainArray "),
            ("cpp", "min-stack", "public:", "private:"),
            ("cpp", "min-stack", "int top()", 'const char* s = "int top()"; int other()'),
            ("javascript", "min-stack", "MinStack.prototype.push", "Other.prototype.push"),
            ("javascript", "min-stack", "function(value)", "function()"),
            ("javascript", "min-stack", "var MinStack = function()", "var MinStack = function(x)"),
            ("javascript", "first-bad-version", "function(n)", "function()"),
            ("javascript", "encode-and-decode-tinyurl", "var decode", "var other"),
            ("javascript", "two-sum", "nums, target", "target, nums"),
            ("javascript", "two-sum", "};", "}; twoSum = null;"),
        ]
        for language, slug, before, after in cases:
            template = self.template(slug, language)
            with self.subTest(slug=slug, mutation=after):
                self.assertIn(before, template)
                with self.assertRaises(StarterOutputDiagnostic) as error:
                    validate_interface(template.replace(before, after), template, language)
                self.assertIn(error.exception.reason, {"CHANGED_SIGNATURE", "CHANGED_CLASS"})

    def test_private_helpers_initializer_and_multiline_declarations(self):
        template = self.template("peeking-iterator", "cpp")
        code = template.replace("Iterator(nums)", "Iterator(nums), cached(0)").replace(
            "public:", "int cached;\nint helper() { return next(); }\npublic:")
        validate_interface(code.replace("int peek()", "int /* comment() */ peek(\n)"), template, "cpp")
        template = self.template("min-stack", "java")
        code = template.replace("public int top()", "private int helper() {return 0;} public int\n top( )")
        validate_interface("class Helper {} \n" + code, template, "java")

    def test_judge_factory_and_two_independent_js_exports(self):
        for slug, old, new in [
            ("first-bad-version", "function(n) {", "function(n) { return isBadVersion(n);"),
            ("encode-and-decode-tinyurl", "function(shortUrl) {}", "function(shortUrl) { return shortUrl; }"),
        ]:
            template = self.template(slug, "javascript")
            code = template.replace(old, new)
            self.assertNotEqual(code, template)
            validate_interface(code, template, "javascript")

    def test_real_linked_validator_handles_all_four_outputs_and_rejects_changed_answer(self):
        slug = "best-time-to-buy-and-sell-stock-with-cooldown"
        for lang, original, stop, answer in [
            ("java", "throw new UnsupportedOperationException();",
             'throw new UnsupportedOperationException("pending");', "return prices[0];"),
            ("cpp", 'throw runtime_error("not implemented");',
             'throw logic_error("pending");', "return prices[0];"),
        ]:
            template = self.template(slug, lang)
            context = {"problem": {"slug": slug, "submissionTemplate": {"code": template}},
                       "approach": {"id": "rolling-state-dp"}}
            # Illustrative bodies test linkage, never algorithmic correctness.
            levels = {f"level{i}": template.replace(original,
                      f"int day = {i};\n// TODO: handle the cooldown\n{stop}") for i in range(1, 4)}
            levels["solution"] = dict(code=template.replace(original, answer),
                                      explanation="Probe", timeComplexity="O(1)", spaceComplexity="O(1)")
            with self.subTest(language=lang):
                result = validate_linked_bundle(levels, context, lang)
                self.assertFalse(any(w["code"] == "CHANGED_SIGNATURE" for w in result["warnings"]))
                self.assertIn(answer, result["solution"]["code"])
                levels["solution"]["code"] = levels["solution"]["code"].replace("maxProfit", "other")
                with self.assertRaises(StarterOutputDiagnostic) as error:
                    validate_linked_bundle(levels, context, lang)
                self.assertEqual(error.exception.reason, "CHANGED_SIGNATURE")

    @unittest.skipUnless(shutil.which("javac"), "javac unavailable")
    def test_java_judge_types_are_scoped_and_type_checked(self):
        for slug, body in [
            ("first-bad-version", "return isBadVersion(n) ? n : 0;"),
            ("find-in-mountain-array", "return mountainArr.get(mountainArr.length() - 1);"),
            ("clone-graph", "return node.neighbors.get(0);"),
        ]:
            template = self.template(slug, "java")
            code = template.replace("throw new UnsupportedOperationException();", body)
            if body not in code:
                code = code.replace("cloneGraph(Node node) {", "cloneGraph(Node node) {" + body)
            code = "// Judge example: public class Provided {}\n" + code
            self.assertIn(body, code)
            self.assertEqual(check_syntax(code, "java", slug=slug)["status"], "PASS", slug)
        self.assertEqual(check_syntax(code, "java", slug="copy-list-with-random-pointer")["status"], "FAIL")
