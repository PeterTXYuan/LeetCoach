"""Disposable 290-to-355 catalog checks; staged editorial remains unapproved."""
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from db_test_support import DatabaseTestCase
from test_catalog_pilot_110 import snapshot
from app.catalog_import import apply_catalog, load_catalog, plan_catalog
from app.editorial_generator import FACT_FIELDS, validate_draft
from app.models import Problem, ProblemSubmissionTemplate
from app.services.problem_repository import find_problem_context


BACKEND_DIR = Path(__file__).resolve().parents[1]
APPROVED_CATALOG = BACKEND_DIR / "catalog" / "problems"
FACTS_355 = BACKEND_DIR / "catalog" / "facts_355"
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


class CatalogPilot355Tests(DatabaseTestCase):
    def test_staged_import_reaches_355_and_preserves_290(self):
        staged_paths = sorted(STAGED_355.glob("*.json"))
        self.assertEqual(len(staged_paths), 65)
        approved = load_catalog(APPROVED_CATALOG)
        self.assertEqual(len(approved["problems"]), 965)
        new_slugs = {path.stem for path in staged_paths}
        later_slugs = ({path.stem for path in STAGED_420.glob("*.json")}
                       | {path.stem for path in STAGED_485.glob("*.json")}
                       | {path.stem for path in STAGED_550.glob("*.json")}
                       | {path.stem for path in STAGED_615.glob("*.json")}
                       | {path.stem for path in STAGED_680.glob("*.json")}
                       | {path.stem for path in STAGED_745.glob("*.json")}
                       | {path.stem for path in STAGED_810.glob("*.json")}
                       | {path.stem for path in STAGED_875.glob("*.json")}
                       | {path.stem for path in STAGED_940.glob("*.json")}
                       | {path.stem for path in STAGED_1005.glob("*.json")})
        original_250 = {
            section: {slug: value for slug, value in records.items()
                      if slug not in new_slugs and slug not in later_slugs}
            for section, records in approved.items()
        }
        self.assertEqual(len(original_250["problems"]), 250)
        apply_catalog(original_250, self.engine)

        with Session(self.engine) as session:
            original_slugs = set(session.scalars(select(Problem.slug)))
            original_290 = snapshot(session, original_slugs)
        self.assertEqual(len(original_290), 290)

        with tempfile.TemporaryDirectory(prefix="leetcoach-355-test-approval-") as directory:
            test_only = Path(directory)
            for path in staged_paths:
                record = json.loads(path.read_text(encoding="utf-8"))
                facts = json.loads((FACTS_355 / path.name).read_text(encoding="utf-8"))
                self.assertIs(record["provenance"]["reviewed"], False)
                approved_record = json.loads(
                    (APPROVED_CATALOG / path.name).read_text(encoding="utf-8")
                )
                self.assertIs(approved_record["provenance"]["reviewed"], True)
                for field in ("slug", "spec", "approaches", "related"):
                    self.assertEqual(approved_record[field], record[field], (path.stem, field))
                validate_draft(record)
                for field in FACT_FIELDS:
                    self.assertEqual(
                        record["spec"][field], facts["spec"][field],
                        (path.stem, field),
                    )
                self.assertEqual(sum(item["isPrimary"] for item in record["approaches"]), 1)
                self.assertIn(len(record["approaches"]), (1, 2))
                record["provenance"]["reviewed"] = True
                (test_only / path.name).write_text(json.dumps(record), encoding="utf-8")

            batch = load_catalog(test_only)
            self.assertEqual(len(batch["problems"]), 65)
            with Session(self.engine) as session:
                plan = plan_catalog(session, batch)
                self.assertEqual(len(plan["create"]), 65)
                self.assertEqual(plan["update"], [])
                self.assertEqual(plan["deleteChildren"], {})
            first = apply_catalog(batch, self.engine)
            self.assertEqual(len(first["create"]), 65)
            second = apply_catalog(batch, self.engine)
            self.assertEqual(len(second["unchanged"]), 65)
            self.assertEqual(second["create"], [])
            self.assertEqual(second["update"], [])

        with Session(self.engine) as session:
            self.assertEqual(session.scalar(select(func.count()).select_from(Problem)), 355)
            self.assertEqual(
                session.scalar(select(func.count()).select_from(ProblemSubmissionTemplate)),
                1420,
            )
            self.assertEqual(session.execute(text("PRAGMA foreign_key_check")).all(), [])
            self.assertEqual(snapshot(session, original_slugs), original_290)
            for slug in batch["problems"]:
                problem = session.scalar(select(Problem).where(Problem.slug == slug))
                primary = [approach for approach in problem.approaches if approach.is_primary]
                self.assertEqual(len(primary), 1, slug)
                for language in ("python", "java", "javascript", "cpp"):
                    context = find_problem_context(
                        session, slug, primary[0].approach_key, language
                    )
                    self.assertEqual(
                        context["problem"]["submissionTemplate"]["language"], language
                    )
                    self.assertEqual(context["approach"]["id"], primary[0].approach_key)

        for slug in (
            "range-sum-query-mutable",
            "linked-list-random-node",
            "design-circular-queue",
            "the-skyline-problem",
            "count-of-range-sum",
        ):
            self.assertEqual(self.client.get(f"/api/problems/{slug}").status_code, 200)
            self.assertEqual(self.client.get(f"/api/problems/{slug}/related").status_code, 200)

        captured = []

        class FakeProvider:
            is_ai_generated = True

            def generate_guidance_bundle(self, context, language):
                captured.append((context, language))
                return {
                    "output": {
                        "level1": "L1", "level2": "L2", "level3": "L3",
                        "solution": {"code": "full"},
                    },
                    "usage": {
                        "promptTokens": 1, "completionTokens": 1, "totalTokens": 2,
                        "latencyMs": 1, "outputChars": 8, "finishReason": "stop",
                    },
                }

        primary_id = next(
            item["id"]
            for item in batch["problems"]["range-sum-query-mutable"]["approaches"]
            if item["isPrimary"]
        )
        with patch("app.main.get_llm_provider", return_value=FakeProvider()), patch(
            "app.main.validate_linked_bundle",
            side_effect=lambda output, context, language: {**output, "warnings": []},
        ), patch(
            "app.main.check_linked_correctness",
            return_value={"status": "NOT_RUN", "summary": "Mocked catalog integration"},
        ):
            response = self.client.post(
                f"/api/problems/range-sum-query-mutable/approaches/{primary_id}/guidance",
                json={"language": "cpp"},
            )
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["policyVersion"], 9)
        self.assertEqual(len(captured), 1)
        self.assertIn("NumArray", captured[0][0]["problem"]["submissionTemplate"]["code"])
