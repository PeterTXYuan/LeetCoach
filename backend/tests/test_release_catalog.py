"""Fresh builds are isolated even when the developer has an existing catalog."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlalchemy import select, text
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from db_test_support import BACKEND_DIR
from app.catalog_import import load_catalog, plan_catalog
from app.database import create_database_engine, get_session
from app.main import app
from app.models import Problem
from app.release_catalog import build_release, verify_release
from app.services.problem_repository import find_hint_problem_context, find_problem_context


class ReleaseCatalogTests(unittest.TestCase):
    def test_fresh_build_and_drift_that_the_json_plan_cannot_see(self):
        with TemporaryDirectory() as directory:
            output = Path(directory) / "release.db"
            build_release(output)
            with self.assertRaises(FileExistsError):
                build_release(output)

            approved = load_catalog(BACKEND_DIR / "catalog" / "problems")
            engine = create_database_engine(URL.create("sqlite", database=str(output)))
            try:
                self.check_linked_endpoint(engine)
                with Session(engine) as session:
                    self.assertEqual(session.scalar(text("SELECT count(*) FROM problems")), 1005)
                    self.assertEqual(session.scalar(text("SELECT count(*) FROM approaches")), 1400)
                    self.assertEqual(session.scalar(text("SELECT count(*) FROM problem_submission_templates")), 4020)
                    self.assertFalse(session.scalar(select(Problem).where(Problem.slug.like("synthetic-%"))))
                    self.check_string_sorted(session)
                    group = session.scalar(select(Problem).where(Problem.slug == "group-anagrams"))
                    example = next(e for e in group.examples if json.loads(e.output_text) == [["a"]])
                    example.output_text = '[["a"]'
                    # The JSON plan still reports a perfect match with a damaged seed.
                    self.assertEqual(len(plan_catalog(session, approved)["unchanged"]), 965)
                    with self.assertRaisesRegex(ValueError, "group-anagrams"):
                        verify_release(session, approved)
            finally:
                engine.dispose()

    def check_linked_endpoint(self, engine):
        def sessions():
            with Session(engine) as session:
                yield session

        def generate(context, language):
            template = context["problem"]["submissionTemplate"]["code"]
            stub = "throw new UnsupportedOperationException();"
            levels = {f"level{i}": template.replace(stub, body + "\n// TODO: narrow the interval\n" + stub)
                      for i, body in enumerate(["int lo = 1;", "int lo = 1, hi = n;",
                                               "int lo = 1, hi = n;\nint mid = lo + (hi - lo) / 2;"], 1)}
            code = template.replace(stub, """
                int lo = 1, hi = n;
                while (lo < hi) {
                    int mid = lo + (hi - lo) / 2;
                    if (isBadVersion(mid)) hi = mid;
                    else lo = mid + 1;
                }
                return lo;""")
            levels["solution"] = dict(code=code, explanation="Keep the first bad version in range.",
                                      timeComplexity="O(log n)", spaceComplexity="O(1)")
            return {"output": levels, "usage": None}

        with patch.dict(app.dependency_overrides, {get_session: sessions}), \
                patch("app.main.get_llm_provider") as provider, TestClient(app) as client:
            provider.return_value.is_ai_generated = True
            provider.return_value.generate_guidance_bundle.side_effect = generate
            response = client.post("/api/problems/first-bad-version/approaches/binary-search-boundary/guidance",
                                   json={"language": "java"})
            self.assertEqual(response.status_code, 200, response.text)
            provider.return_value.generate_guidance_bundle.assert_called_once()
            data = response.json()
            self.assertEqual(data["policyVersion"], 9)
            self.assertEqual(data["verification"]["status"], "NOT_RUN")
            self.assertNotIn("UnsupportedOperationException", data["solution"]["code"])
            self.assertNotIn("CHANGED_SIGNATURE", [w["code"] for w in data["warnings"]])

    def check_string_sorted(self, session):
        slug = "minimum-number-of-operations-to-make-string-sorted"
        facts = json.loads((BACKEND_DIR / "catalog" / "facts_1005" / f"{slug}.json").read_text("utf8"))
        description = facts["spec"]["taskFacts"][0]
        self.assertIn("longest nondecreasing suffix", description)
        self.assertIn("rightmost", description)
        hints = find_hint_problem_context(session, slug)
        self.assertEqual(hints["problem"]["description"], description)
        for language in ("python", "java", "javascript", "cpp"):
            context = find_problem_context(session, slug, "lexicographic-rank", language)
            self.assertEqual(context["problem"]["description"], description)
        # Directly simulate the specified descent, including duplicate letters.
        for example in hints["problem"]["examples"]:
            chars = list(json.loads(example["input"].split("=")[1]))
            steps = 0
            while chars != sorted(chars):
                i = max(j for j in range(1, len(chars)) if chars[j] < chars[j - 1])
                j = max(j for j in range(i, len(chars)) if chars[j] < chars[i - 1])
                chars[i - 1], chars[j] = chars[j], chars[i - 1]
                chars[i:] = reversed(chars[i:])
                steps += 1
            self.assertEqual(steps, int(example["output"]))
