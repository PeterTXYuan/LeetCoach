"""Approved 615-to-680 catalog checks; staged editorial remains unapproved."""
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
FACTS_680 = BACKEND_DIR / "catalog" / "facts_680"
STAGED_680 = BACKEND_DIR / "catalog" / "staged_680"


class CatalogPilot680Tests(DatabaseTestCase):
    def test_approved_import_reaches_680_and_preserves_615(self):
        staged_paths = sorted(STAGED_680.glob("*.json"))
        self.assertEqual(len(staged_paths), 65)
        approved = load_catalog(APPROVED_CATALOG)
        self.assertEqual(len(approved["problems"]), 965)
        new_slugs = {path.stem for path in staged_paths}
        later_slugs = {path.stem for path in (BACKEND_DIR / "catalog" / "staged_745").glob("*.json")}
        later_slugs |= {path.stem for path in (BACKEND_DIR / "catalog" / "staged_810").glob("*.json")}
        later_slugs |= {path.stem for path in (BACKEND_DIR / "catalog" / "staged_875").glob("*.json")}
        later_slugs |= {path.stem for path in (BACKEND_DIR / "catalog" / "staged_940").glob("*.json")}
        later_slugs |= {path.stem for path in (BACKEND_DIR / "catalog" / "staged_1005").glob("*.json")}
        original_575 = {
            section: {slug: value for slug, value in records.items()
                      if slug not in new_slugs and slug not in later_slugs}
            for section, records in approved.items()
        }
        self.assertEqual(len(original_575["problems"]), 575)
        apply_catalog(original_575, self.engine)

        with Session(self.engine) as session:
            baseline_slugs = set(session.scalars(select(Problem.slug)))
            baseline = snapshot(session, baseline_slugs)
        self.assertEqual(len(baseline), 615)

        with tempfile.TemporaryDirectory(prefix="leetcoach-680-test-approval-") as directory:
            test_only = Path(directory)
            numbers = set()
            for path in staged_paths:
                record = json.loads(path.read_text(encoding="utf-8"))
                facts = json.loads((FACTS_680 / path.name).read_text(encoding="utf-8"))
                self.assertIs(record["provenance"]["reviewed"], False)
                approved_record = json.loads(
                    (APPROVED_CATALOG / path.name).read_text(encoding="utf-8")
                )
                self.assertIs(approved_record["provenance"]["reviewed"], True)
                for field in ("slug", "spec", "approaches", "related"):
                    self.assertEqual(approved_record[field], record[field],
                                     (path.stem, field))
                self.assertNotIn(record["slug"], baseline_slugs)
                number = record["spec"]["leetcodeNumber"]
                self.assertNotIn(number, numbers)
                numbers.add(number)
                validate_draft(record)
                for field in FACT_FIELDS:
                    self.assertEqual(record["spec"][field], facts["spec"][field],
                                     (path.stem, field))
                self.assertEqual(sum(item["isPrimary"] for item in record["approaches"]), 1)
                self.assertIn(len(record["approaches"]), (1, 2))
                for group in record["related"].values():
                    for card in group:
                        self.assertIn(card["slug"], baseline_slugs,
                                      (record["slug"], card["slug"]))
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
            self.assertEqual(first["update"], [])
            self.assertEqual(first["deleteChildren"], {})
            second = apply_catalog(batch, self.engine)
            self.assertEqual(len(second["unchanged"]), 65, second)
            self.assertEqual(second["create"], [])
            self.assertEqual(second["update"], [])
            self.assertEqual(second["deleteChildren"], {})

        with Session(self.engine) as session:
            self.assertEqual(session.scalar(select(func.count()).select_from(Problem)), 680)
            self.assertEqual(
                session.scalar(select(func.count()).select_from(ProblemSubmissionTemplate)),
                2720,
            )
            self.assertEqual(session.execute(text("PRAGMA foreign_key_check")).all(), [])
            self.assertEqual(snapshot(session, baseline_slugs), baseline)
            for slug in batch["problems"]:
                problem = session.scalar(select(Problem).where(Problem.slug == slug))
                primary = [item for item in problem.approaches if item.is_primary]
                self.assertEqual(len(primary), 1, slug)
                for language in ("python", "java", "javascript", "cpp"):
                    context = find_problem_context(session, slug,
                                                   primary[0].approach_key, language)
                    self.assertEqual(context["problem"]["submissionTemplate"]["language"],
                                     language)
                    self.assertEqual(context["approach"]["id"],
                                     primary[0].approach_key)

        for slug in batch["problems"]:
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

        selected_slug = "maximum-sum-bst-in-binary-tree"
        primary_id = next(
            item["id"] for item in batch["problems"][selected_slug]["approaches"]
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
                f"/api/problems/{selected_slug}/approaches/{primary_id}/guidance",
                json={"language": "cpp"},
            )
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["policyVersion"], 9)
        self.assertEqual(len(captured), 1)
        self.assertIn("maxSumBST",
                      captured[0][0]["problem"]["submissionTemplate"]["code"])
