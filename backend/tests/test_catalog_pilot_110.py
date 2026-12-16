"""Disposable 60-to-110 catalog checks; staged editorial stays unapproved."""
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

from sqlalchemy import func, inspect, select, text
from sqlalchemy.orm import Session

from db_test_support import DatabaseTestCase
from app.catalog_import import apply_catalog, load_catalog, plan_catalog
from app.editorial_generator import FACT_FIELDS
from app.models import Problem, ProblemSubmissionTemplate
from app.services.problem_repository import find_problem_context


BACKEND_DIR = Path(__file__).resolve().parents[1]
APPROVED_CATALOG = BACKEND_DIR / "catalog" / "problems"
STAGED_110 = BACKEND_DIR / "catalog" / "staged_110"
STAGED_160 = BACKEND_DIR / "catalog" / "staged_160"
STAGED_225 = BACKEND_DIR / "catalog" / "staged_225"
STAGED_290 = BACKEND_DIR / "catalog" / "staged_290"
STAGED_355 = BACKEND_DIR / "catalog" / "staged_355"
STAGED_420 = BACKEND_DIR / "catalog" / "staged_420"
STAGED_485 = BACKEND_DIR / "catalog" / "staged_485"
STAGED_550 = BACKEND_DIR / "catalog" / "staged_550"
STAGED_615 = BACKEND_DIR / "catalog" / "staged_615"
STAGED_680 = BACKEND_DIR / "catalog" / "staged_680"
STAGED_745 = BACKEND_DIR / "catalog" / "staged_745"
STAGED_810 = BACKEND_DIR / "catalog" / "staged_810"
STAGED_875 = BACKEND_DIR / "catalog" / "staged_875"
STAGED_940 = BACKEND_DIR / "catalog" / "staged_940"
STAGED_1005 = BACKEND_DIR / "catalog" / "staged_1005"


def columns(item):
    return tuple((column.key, getattr(item, column.key))
                 for column in inspect(item).mapper.column_attrs)


def snapshot(session, slugs):
    result = {}
    for problem in session.scalars(select(Problem).where(Problem.slug.in_(slugs)).order_by(Problem.slug)):
        result[problem.slug] = (
            columns(problem),
            tuple(columns(item) for item in problem.constraints),
            tuple(columns(item) for item in problem.examples),
            tuple(columns(item) for item in problem.submission_templates),
            tuple((columns(approach),
                   columns(approach.recognition_signals) if approach.recognition_signals else None,
                   tuple(columns(bullet) for bullet in approach.recognition_signals.bullets)
                   if approach.recognition_signals else ()) for approach in problem.approaches),
            tuple(columns(item) for item in problem.related_problems),
        )
    return result


class CatalogPilot110Tests(DatabaseTestCase):
    def test_staged_import_is_disposable_repeatable_and_preserves_60(self):
        self.assertEqual(len(list(STAGED_110.glob("*.json"))), 50)
        approved = load_catalog(APPROVED_CATALOG)
        self.assertEqual(len(approved["problems"]), 965)
        new_slugs = {path.stem for path in STAGED_110.glob("*.json")}
        later_slugs = ({path.stem for path in STAGED_160.glob("*.json")}
                       | {path.stem for path in STAGED_225.glob("*.json")}
                       | {path.stem for path in STAGED_290.glob("*.json")}
                       | {path.stem for path in STAGED_355.glob("*.json")}
                       | {path.stem for path in STAGED_420.glob("*.json")}
                       | {path.stem for path in STAGED_485.glob("*.json")}
                       | {path.stem for path in STAGED_550.glob("*.json")}
                       | {path.stem for path in STAGED_615.glob("*.json")}
                       | {path.stem for path in STAGED_680.glob("*.json")}
                       | {path.stem for path in STAGED_745.glob("*.json")}
                       | {path.stem for path in STAGED_810.glob("*.json")}
                       | {path.stem for path in STAGED_875.glob("*.json")}
                       | {path.stem for path in STAGED_940.glob("*.json")}
                       | {path.stem for path in STAGED_1005.glob("*.json")})
        original_20 = {section: {slug: value for slug, value in records.items()
                                 if slug not in new_slugs and slug not in later_slugs}
                       for section, records in approved.items()}
        self.assertEqual(len(original_20["problems"]), 20)
        apply_catalog(original_20, self.engine)
        with Session(self.engine) as session:
            first_60 = snapshot(session, set(session.scalars(select(Problem.slug))))
        self.assertEqual(len(first_60), 60)

        with tempfile.TemporaryDirectory(prefix="leetcoach-110-test-approval-") as directory:
            test_only = Path(directory)
            for path in STAGED_110.glob("*.json"):
                record = json.loads(path.read_text(encoding="utf-8"))
                self.assertIs(record["provenance"]["reviewed"], False)
                approved_record = json.loads((APPROVED_CATALOG / path.name).read_text(encoding="utf-8"))
                self.assertIs(approved_record["provenance"]["reviewed"], True)
                for field in ("slug", "spec", "approaches", "related"):
                    self.assertEqual(approved_record[field], record[field], (path.stem, field))
                facts = json.loads((BACKEND_DIR / "catalog" / "facts_110" / path.name).read_text(encoding="utf-8"))
                for field in FACT_FIELDS:
                    self.assertEqual(record["spec"][field], facts["spec"][field], (path.stem, field))
                record["provenance"]["reviewed"] = True
                (test_only / path.name).write_text(json.dumps(record), encoding="utf-8")
            batch = load_catalog(test_only)
            self.assertEqual(len(batch["problems"]), 50)
            with Session(self.engine) as session:
                self.assertEqual(len(plan_catalog(session, batch)["create"]), 50)
            first = apply_catalog(batch, self.engine)
            self.assertEqual(len(first["create"]), 50)
            second = apply_catalog(batch, self.engine)
            self.assertEqual(len(second["unchanged"]), 50)
            self.assertEqual(second["create"], [])
            self.assertEqual(second["update"], [])

        with Session(self.engine) as session:
            self.assertEqual(session.scalar(select(func.count()).select_from(Problem)), 110)
            self.assertEqual(session.scalar(select(func.count()).select_from(ProblemSubmissionTemplate)), 440)
            self.assertEqual(session.execute(text("PRAGMA foreign_key_check")).all(), [])
            self.assertEqual(snapshot(session, set(first_60)), first_60)
            for slug in batch["problems"]:
                problem = session.scalar(select(Problem).where(Problem.slug == slug))
                primary = [approach for approach in problem.approaches if approach.is_primary]
                self.assertEqual(len(primary), 1, slug)
                for language in ("python", "java", "javascript", "cpp"):
                    context = find_problem_context(session, slug, primary[0].approach_key, language)
                    self.assertEqual(context["problem"]["submissionTemplate"]["language"], language)
                    self.assertEqual(context["approach"]["id"], primary[0].approach_key)

        for slug in ("single-number", "search-insert-position", "n-queens",
                     "critical-connections-in-a-network", "serialize-and-deserialize-binary-tree"):
            self.assertEqual(self.client.get(f"/api/problems/{slug}").status_code, 200)
            self.assertEqual(self.client.get(f"/api/problems/{slug}/related").status_code, 200)

        captured = []

        class FakeProvider:
            is_ai_generated = True

            def generate_guidance_bundle(self, context, language):
                captured.append((context, language))
                return {"output": {"level1": "L1", "level2": "L2", "level3": "L3",
                                   "solution": {"code": "full"}},
                        "usage": {"promptTokens": 1, "completionTokens": 1,
                                  "totalTokens": 2, "latencyMs": 1,
                                  "outputChars": 8, "finishReason": "stop"}}

        with patch("app.main.get_llm_provider", return_value=FakeProvider()), patch(
            "app.main.validate_linked_bundle",
            side_effect=lambda output, context, language: {**output, "warnings": []}
        ), patch("app.main.check_linked_correctness",
                 return_value={"status": "NOT_RUN", "summary": "No isolated fixture in this import test"}):
            response = self.client.post(
                "/api/problems/serialize-and-deserialize-binary-tree/approaches/"
                + next(approach["id"] for approach in batch["problems"]["serialize-and-deserialize-binary-tree"]["approaches"] if approach["isPrimary"])
                + "/guidance", json={"language": "javascript"})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["policyVersion"], 9)
        self.assertEqual(len(captured), 1)
        self.assertIn("var serialize", captured[0][0]["problem"]["submissionTemplate"]["code"])
