"""Approved 680-to-745 catalog and historical baseline regression."""

import json
from pathlib import Path
from unittest.mock import patch

from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from app.catalog_import import apply_catalog, load_catalog, plan_catalog
from app.editorial_generator import FACT_FIELDS
from app.models import Problem, ProblemSubmissionTemplate
from app.services.problem_repository import find_problem_context
from db_test_support import DatabaseTestCase
from test_catalog_pilot_110 import snapshot


BACKEND = Path(__file__).resolve().parents[1]
FACTS = BACKEND / "catalog" / "facts_745"
STAGED = BACKEND / "catalog" / "staged_745"
APPROVED = BACKEND / "catalog" / "problems"


class CatalogPilot745Tests(DatabaseTestCase):
    def test_approved_batch_preserves_680_and_is_idempotent(self):
        paths = sorted(STAGED.glob("*.json"))
        self.assertEqual(len(paths), 65)
        approved = load_catalog(APPROVED)
        self.assertEqual(len(approved["problems"]), 965)
        new_slugs = {path.stem for path in paths}
        later_slugs = {path.stem for path in (BACKEND / "catalog" / "staged_810").glob("*.json")}
        later_slugs |= {path.stem for path in (BACKEND / "catalog" / "staged_875").glob("*.json")}
        later_slugs |= {path.stem for path in (BACKEND / "catalog" / "staged_940").glob("*.json")}
        later_slugs |= {path.stem for path in (BACKEND / "catalog" / "staged_1005").glob("*.json")}
        original_640 = {
            section: {slug: value for slug, value in records.items()
                      if slug not in new_slugs and slug not in later_slugs}
            for section, records in approved.items()
        }
        self.assertEqual(len(original_640["problems"]), 640)
        apply_catalog(original_640, self.engine)

        with Session(self.engine) as session:
            baseline_slugs = set(session.scalars(select(Problem.slug)))
            baseline = snapshot(session, baseline_slugs)
        self.assertEqual(len(baseline), 680)

        numbers = set()
        for path in paths:
            record = json.loads(path.read_text(encoding="utf-8"))
            facts = json.loads((FACTS / path.name).read_text(encoding="utf-8"))
            promoted = json.loads((APPROVED / path.name).read_text(encoding="utf-8"))
            self.assertEqual(record["slug"], path.stem)
            self.assertFalse(record["provenance"]["reviewed"])
            self.assertTrue(promoted["provenance"]["reviewed"])
            self.assertEqual(promoted["provenance"]["permissionNote"],
                             facts["provenance"]["permissionNote"])
            for field in ("slug", "spec", "approaches", "related"):
                self.assertEqual(promoted[field], record[field], (path.stem, field))
            self.assertNotIn(record["slug"], baseline_slugs)
            number = record["spec"]["leetcodeNumber"]
            self.assertNotIn(number, numbers)
            numbers.add(number)
            for field in FACT_FIELDS:
                self.assertEqual(record["spec"][field], facts["spec"][field])

        batch = {
            section: {slug: value for slug, value in records.items()
                      if slug in new_slugs}
            for section, records in approved.items()
        }
        self.assertEqual(len(batch["problems"]), 65)
        with Session(self.engine) as session:
            plan = plan_catalog(session, batch)
            self.assertEqual(len(plan["create"]), 65)
            self.assertEqual(plan["update"], [])
            self.assertEqual(plan["deleteChildren"], {})
        first = apply_catalog(batch, self.engine)
        self.assertEqual(len(first["create"]), 65)
        self.assertEqual(first["update"], [])
        second = apply_catalog(batch, self.engine)
        self.assertEqual(len(second["unchanged"]), 65)
        self.assertEqual(second["create"], [])
        self.assertEqual(second["update"], [])
        self.assertEqual(second["deleteChildren"], {})

        with Session(self.engine) as session:
            self.assertEqual(session.scalar(select(func.count()).select_from(Problem)), 745)
            self.assertEqual(
                session.scalar(select(func.count()).select_from(ProblemSubmissionTemplate)),
                2980,
            )
            self.assertEqual(session.execute(text("PRAGMA foreign_key_check")).all(), [])
            self.assertEqual(snapshot(session, baseline_slugs), baseline)
            for slug in batch["problems"]:
                problem = session.scalar(select(Problem).where(Problem.slug == slug))
                primary = [item for item in problem.approaches if item.is_primary]
                self.assertEqual(len(primary), 1)
                for language in ("python", "java", "javascript", "cpp"):
                    context = find_problem_context(
                        session, slug, primary[0].approach_key, language
                    )
                    self.assertEqual(
                        context["problem"]["submissionTemplate"]["language"], language
                    )

        for slug in batch["problems"]:
            self.assertEqual(self.client.get(f"/api/problems/{slug}").status_code, 200)
            self.assertEqual(
                self.client.get(f"/api/problems/{slug}/related").status_code, 200
            )

        selected_slug = next(iter(batch["problems"]))
        primary_id = next(
            item["id"] for item in batch["problems"][selected_slug]["approaches"]
            if item["isPrimary"]
        )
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

        with patch("app.main.get_llm_provider", return_value=FakeProvider()), patch(
            "app.main.validate_linked_bundle",
            side_effect=lambda output, context, language: {**output, "warnings": []},
        ), patch(
            "app.main.check_linked_correctness",
            return_value={"status": "NOT_RUN", "summary": "Mocked catalog integration"},
        ):
            response = self.client.post(
                f"/api/problems/{selected_slug}/approaches/{primary_id}/guidance",
                json={"language": "cpp"},
            )
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["policyVersion"], 9)
        self.assertEqual(len(captured), 1)
        self.assertEqual(captured[0][1], "cpp")
