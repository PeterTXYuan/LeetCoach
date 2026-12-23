"""Local evaluation only. Program execution is restricted to the isolated runner."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from threading import BoundedSemaphore

from app.llm.judge_stubs import judge_stub
from app.llm.starter_syntax import check_syntax as structural_check
from app.llm.submission_interface import masked_source
from evaluation.correctness import compiler_environment


_COMPILERS = BoundedSemaphore(2)
_JAVA_NODES = """
class ListNode { int val; ListNode next; ListNode() {} ListNode(int v) {val=v;}
ListNode(int v, ListNode n) {val=v; next=n;} }
class TreeNode { int val; TreeNode left, right; TreeNode() {} TreeNode(int v) {val=v;}
TreeNode(int v, TreeNode l, TreeNode r) {val=v; left=l; right=r;} }
"""
_CPP_NODES = """
struct ListNode { int val; ListNode* next; ListNode(int v=0, ListNode* n=nullptr):val(v),next(n){} };
struct TreeNode { int val; TreeNode *left,*right; TreeNode(int v=0, TreeNode* l=nullptr, TreeNode* r=nullptr):val(v),left(l),right(r){} };
"""


def check_syntax(code: str, language: str, *, slug: str = "") -> dict:
    """Offline compiler probes only. Never imported by the API."""
    result = structural_check(code, language, slug=slug)
    if result["status"] != "NOT_RUN":
        return result
    tool = {"java": "javac", "javascript": "node", "cpp": "g++"}[language]
    executable = shutil.which(tool)
    if not executable:
        return {"status": "NOT_RUN", "summary": f"{tool} is unavailable; structural checks only"}
    if not _COMPILERS.acquire(timeout=2):
        return {"status": "FAIL", "summary": "Syntax validation busy; retry generation"}
    try:
        with tempfile.TemporaryDirectory(prefix="leetcoach-syntax-") as temporary:
            root = Path(temporary)
            if language == "java":
                # A judge API comment can include an example public class.
                declarations = masked_source(code)
                class_name = re.search(r"\bpublic\s+class\s+(\w+)", declarations)
                path = root / ((class_name.group(1) if class_name else "Solution") + ".java")
                node_types = _JAVA_NODES if re.search(r"\b(?:ListNode|TreeNode)\b", declarations) else ""
                source = "import java.util.*;\n" + code + "\n" + node_types + judge_stub(slug, language)
                command = [executable, "-J-Xmx128m", "-proc:none", "-encoding", "UTF-8", "-d", temporary, str(path)]
            elif language == "cpp":
                path = root / "solution.cpp"
                headers = "\n".join(f"#include <{header}>" for header in (
                    "vector", "string", "unordered_map", "unordered_set", "map", "set", "stack", "queue",
                    "deque", "algorithm", "utility", "stdexcept", "climits", "cctype", "functional"))
                source = (headers + "\nusing namespace std;\n" + _CPP_NODES
                          + judge_stub(slug, language) + "\n" + code)
                command = [executable, "-std=c++17", "-fsyntax-only", "-fmax-errors=3", str(path)]
            else:
                path = root / "solution.js"
                source = code
                command = [executable, "--check", str(path)]
            path.write_text(source, encoding="utf-8")
            try:
                result = subprocess.run(command, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                        stderr=subprocess.DEVNULL, timeout=8, cwd=temporary, env=compiler_environment(temporary),
                                        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            except (OSError, subprocess.TimeoutExpired):
                return {"status": "FAIL", "summary": "Bounded syntax check could not complete"}
            return {"status": "PASS" if result.returncode == 0 else "FAIL",
                    "summary": f"{language} syntax/compilation check"}
    finally:
        _COMPILERS.release()


def check_linked_correctness(slug: str, language: str, code: str) -> dict:
    """Execute only in the existing WSL bubblewrap runner, never on the API host."""
    from evaluation.correctness import FIXTURES, execute_solution, probe_sandbox
    if slug not in FIXTURES:
        return {"status": "NOT_RUN", "summary": "No representative fixture for this problem"}
    if language not in {"python", "cpp"} or language == "cpp" and slug not in {"two-sum", "3sum"}:
        return {"status": "NOT_RUN", "summary": "No isolated fixture harness for this language and problem"}
    available, reason = probe_sandbox()
    if not available:
        return {"status": "NOT_RUN", "summary": f"Isolated runner unavailable: {reason}"}
    with tempfile.TemporaryDirectory(prefix="leetcoach-guidance-") as temp:
        result = execute_solution(slug, language, code, Path(temp), sandbox_available=True)
    return {"status": result["status"], "summary": result["summary"]}
