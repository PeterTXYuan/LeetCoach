"""Build a new, verified catalog file without opening the development DB."""
import argparse
import hashlib
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from alembic import command
from alembic.config import Config
from sqlalchemy import select, text
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session

from app.catalog_import import apply_catalog, load_catalog, plan_catalog
from app.database import BACKEND_DIR, create_database_engine, get_database_url
from app.llm.groq_provider import guidance_messages
from app.llm.starter_batch import model_context
from app.models import Problem
from app.seed import seed_data
from app.services.problem_repository import find_problem_context, serialize_approach, serialize_problem_context
from app.stable_data import CURATED_PROBLEMS, CURATED_PROBLEM_SPECS, CURATED_RELATED_PROBLEMS


def release_prompts(session):
    """Every hosted request uses a fixed catalog approach and, for code, one template."""
    for problem in session.scalars(select(Problem).order_by(Problem.slug)):
        facts = serialize_problem_context(problem)
        for approach in sorted(problem.approaches, key=lambda a: a.approach_key):
            context = {"problem": facts, "approach": serialize_approach(approach)}
            yield guidance_messages(context)
            for template in sorted(problem.submission_templates, key=lambda t: t.language):
                signature = {"language": template.language, "code": template.code}
                yield guidance_messages({**context, "problem": {**facts, "submissionTemplate": signature}},
                                        template.language)


def prompt_digest(messages):
    digest = hashlib.sha256()
    for pair in messages:
        digest.update(json.dumps(pair, ensure_ascii=False).encode() + b"\n")
    return digest.hexdigest()


def verify_release(session, approved):
    """Use the importer's content comparison for both sources, including legacy children."""
    sources = {
        "problems": {**CURATED_PROBLEMS, **approved["problems"]},
        "specs": {**CURATED_PROBLEM_SPECS, **approved["specs"]},
        "related": {**CURATED_RELATED_PROBLEMS, **approved["related"]},
    }
    if session.execute(text("PRAGMA integrity_check")).scalars().all() != ["ok"]:
        raise ValueError("SQLite integrity check failed")
    if session.execute(text("PRAGMA foreign_key_check")).first():
        raise ValueError("Broken catalog foreign keys")
    actual = set(session.scalars(select(Problem.slug)))
    expected = set(sources["problems"])
    if actual != expected or len(actual) != 1005 or len(approved["problems"]) != 965:
        raise ValueError(f"Unexpected catalog membership: {len(actual)} rows, diff {sorted(actual ^ expected)}")
    # A plan is read-only. Never apply the combined batch to a database.
    plan = plan_catalog(session, sources)
    if set(plan["unchanged"]) != expected or plan["deleteChildren"]:
        raise ValueError(f"Source parity failed: {plan['update'] + plan['create']}")
    approaches = contexts = 0
    for problem in session.scalars(select(Problem)):
        primary = [a for a in problem.approaches if a.is_primary]
        if len(primary) != 1:
            raise ValueError(f"{problem.slug}: expected one primary approach")
        approaches += len(problem.approaches)
        for language in ("python", "java", "javascript", "cpp"):
            context = find_problem_context(session, problem.slug, primary[0].approach_key, language)
            if not context:
                raise ValueError(f"{problem.slug}: missing {language} context")
            model_context(context, language)
            contexts += 1
    if (approaches, contexts) != (1400, 4020):
        raise ValueError(f"Unexpected totals: {approaches} approaches, {contexts} contexts")
    # Freeze the measured inputs without downloading a tokenizer on Render.
    if prompt_digest(release_prompts(session)) != "fc8d13010f53b2e03a938a8d3ca8948678312280b3dd776f77a44faccbd56238":
        raise ValueError("Hosted prompts changed. Re-measure Harmony tokens before releasing.")


def build_release(output: Path):
    output = output.resolve()
    configured = get_database_url()
    protected = {BACKEND_DIR / "leetcoach.db"}
    if configured.get_backend_name() == "sqlite" and configured.database:
        protected.add(Path(configured.database).resolve())
    if output in protected or output.exists():
        raise FileExistsError(f"Refusing to replace an existing or configured database: {output}")
    approved = load_catalog(BACKEND_DIR / "catalog" / "problems")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as directory:
        candidate = Path(directory) / "candidate.db"
        engine = create_database_engine(URL.create("sqlite", database=str(candidate)))
        try:
            config = Config(str(BACKEND_DIR / "alembic.ini"))
            with engine.begin() as connection:
                config.attributes["connection"] = connection
                command.upgrade(config, "head")
            with Session(engine) as session, session.begin():
                seed_data(session)
            with Session(engine) as session:
                plan = plan_catalog(session, approved)
            if (len(plan["create"]) != 965 or plan["update"] or plan["unchanged"]
                    or plan["deleteChildren"]):
                raise ValueError("Expected 965 creates on top of the legacy seed")
            if apply_catalog(approved, engine) != plan:
                raise ValueError("Import differed from its plan")
            with Session(engine) as session:
                verify_release(session, approved)
        finally:
            engine.dispose()
        # Publish only after all checks, atomically and without replacing a concurrent build.
        os.link(candidate, output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=BACKEND_DIR / "release" / "leetcoach-1005.db")
    args = parser.parse_args()
    build_release(args.output)
    print(f"Verified {args.output}: 40 legacy + 965 approved, 1,400 approaches, 4,020 contexts")
