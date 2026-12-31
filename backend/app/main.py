import hashlib
import logging
import os
import re
from uuid import uuid4

from fastapi import APIRouter, Depends, FastAPI, HTTPException, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database import engine, get_session
from app.runtime import BETA
from app.llm.base import (
    ProviderConfigurationError, ProviderOutputError, ProviderUnavailableError, StarterOutputDiagnostic,
    STARTER_CODE_POLICY_VERSION, LEGACY_STARTER_CODE_POLICY_VERSION,
    LINKED_GUIDANCE_POLICY_VERSION,
    STARTER_LEVEL_NAMES, SUPPORTED_STARTER_LANGUAGES,
    validate_hints, validate_starter_code,
)
from app.llm.provider_factory import get_llm_provider
from app.llm.groq_provider import guidance_messages
from app.llm.starter_diagnostics import failure_metadata, linked_log_fields, observe
from app.llm.solution_validation import validate_solution
from app.llm.starter_batch import model_context, validate_starter_batch
from app.llm.linked_guidance import validate_linked_bundle, check_linked_correctness
from app.services.problem_repository import (
    find_hint_problem_context, find_problem_analysis, find_problem_context, find_related_problems,
)

app = FastAPI(title="LeetCoach API", openapi_url=None if BETA else "/openapi.json",
              redirect_slashes=not BETA)
legacy = APIRouter()
logger = logging.getLogger(__name__)

if BETA:
    from app.beta import coaching_headers, configure_beta
    configure_beta(app, engine, BETA)
else:
    app.add_middleware(
        CORSMiddleware,
        allow_origin_regex=r"^(chrome-extension://.*|http://localhost(:[0-9]+)?|http://127\.0\.0\.1(:[0-9]+)?)$",
        allow_methods=["GET", "POST"],
        allow_headers=["*"],
        expose_headers=["Retry-After", "X-LeetCoach-Revision"],
    )


def billable(request: Request, context: dict, language: str | None, generate):
    if not BETA:
        return generate(None)
    if BETA.provider == "off":
        raise HTTPException(503, detail={"reason": "AI_DISABLED"})
    slug, approach_id = context["problem"]["slug"], context["approach"]["id"]
    # Reject obviously undersized operator bounds before reserving or sending.
    # This byte guard is independent of the audited hosted token reservation.
    messages = guidance_messages(context, language)
    if sum(len(m["content"].encode()) for m in messages) + 1024 > BETA.limits.max_input:
        raise HTTPException(503, detail={"reason": "AI_INPUT_LIMIT"})
    kind = "linked" if language else "hint"
    # Both hint routes have the same canonical key after primary resolution.
    key = "|".join((BETA.digest, os.environ["LEETCOACH_LLM_MODEL"], str(LINKED_GUIDANCE_POLICY_VERSION),
                    kind, slug, approach_id, language or ""))
    return request.app.state.ledger.run(request.state.network, request.state.install, key, kind, generate,
                                        getattr(request.state, "action", None))


def provider_error(exc: ProviderUnavailableError) -> HTTPException:
    """Keep SDK messages private. Publish a bounded retry hint, never retry inline."""
    diagnostic = failure_metadata(exc)
    reason = diagnostic["reason"]
    if reason == "PROVIDER_TIMEOUT":
        return HTTPException(504, detail=diagnostic)
    status = 429 if reason == "PROVIDER_RATE_LIMITED" else 503
    headers = getattr(getattr(exc.__cause__, "response", None), "headers", {})
    retry = str(headers.get("retry-after", ""))
    seconds = int(retry) if re.fullmatch(r"[0-9]{1,5}", retry) else 0
    if not 1 <= seconds <= 86400:
        seconds = 60 if status == 429 else 30
    return HTTPException(status, detail=diagnostic, headers={"Retry-After": str(seconds)})


class SolutionRequest(BaseModel):
    language: str


class StarterCodeRequest(BaseModel):
    language: str
    level: int = Field(strict=True, ge=1, le=3)


class StarterBatchRequest(BaseModel, extra="forbid"):
    language: str = Field(max_length=16)


@app.post("/api/problems/{slug}/approaches/{approach_id}/guidance")
def generate_linked_guidance(
    http: Request, slug: str, approach_id: str, request: StarterBatchRequest,
    session: Session = Depends(get_session),
):
    analysis = find_problem_analysis(session, slug)
    if analysis is None:
        raise HTTPException(status_code=404, detail="This problem is not available in the LeetCoach catalog yet.")
    if not any(item["id"] == approach_id for item in analysis["approaches"]):
        raise HTTPException(status_code=404, detail="This approach is not available for the requested LeetCoach problem.")
    language = request.language.lower()
    if language not in SUPPORTED_STARTER_LANGUAGES:
        raise HTTPException(status_code=400, detail="Unsupported guidance language.")
    context = find_problem_context(session, slug, approach_id, language)
    if context is None:
        raise HTTPException(status_code=404, detail="Submission template is not available.")
    # Context is plain data. Release the read connection before waiting for AI.
    session.close()
    return billable(http, context, language,
                    lambda limit: generate_bundle(slug, approach_id, context, language, limit))


def generate_bundle(slug, approach_id, context, language, limit=None):
    try:
        model_context(context, language)
        provider = get_llm_provider(linked_limit=limit) if limit is not None else get_llm_provider()
        if provider.is_ai_generated:
            generated = provider.generate_guidance_bundle(context, language)
            if not isinstance(generated, dict) or "output" not in generated:
                raise StarterOutputDiagnostic("Invalid provider envelope", "INVALID_BATCH_FIELDS")
            bundle = validate_linked_bundle(generated["output"], context, language)
            observe({"kind": "quality", "warnings": len(bundle["warnings"])})
            verification = check_linked_correctness(slug, language, bundle["solution"]["code"])
            if isinstance(verification, dict) and verification.get("status") == "FAIL":
                observe({"kind": "verification", "status": "FAIL"})
                raise StarterOutputDiagnostic("Answer failed checks", "CORRECTNESS_FIXTURE_FAILED",
                                              "verification", scope="solution")
            if (not isinstance(verification, dict) or verification.get("status") not in ("PASS", "NOT_RUN")
                    or not isinstance(verification.get("summary"), str) or not verification["summary"].strip()):
                raise StarterOutputDiagnostic("Invalid verification result", "INVALID_VERIFICATION",
                                              "verification", scope="solution")
            observe({"kind": "verification", "status": verification["status"]})
            kind = "linked"
            usage = generated.get("usage")
        else:
            # The offline fixtures predate linked generation. Never claim lineage.
            batch = validate_starter_batch(provider.generate_starter_batch(context, language),
                                           context, language)
            bundle = {**batch, "solution": None, "warnings": []}
            try:
                bundle["solution"] = provider.generate_solution(context, language)
            except ProviderUnavailableError:
                pass
            verification = {"status": "NOT_RUN", "summary": "Offline curated responses are separate fixtures"}
            kind = "starterOnlyMock"
            usage = None
    except (RecursionError, UnicodeError):
        raise HTTPException(status_code=502, detail={"reason": "INVALID_STRUCTURE"}) from None
    except ProviderConfigurationError:
        raise HTTPException(status_code=503, detail="Guidance provider is not configured.")
    except (ProviderUnavailableError, ProviderOutputError) as exc:
        diagnostic = failure_metadata(exc)
        details = linked_log_fields(exc, language)
        observe({"kind": "failure", **diagnostic, **details})
        logger.warning("Linked guidance rejected reason=%s %s", diagnostic["reason"],
                       " ".join(f"{key}={value}" for key, value in details.items()))
        if isinstance(exc, ProviderUnavailableError):
            raise provider_error(exc) from None
        raise HTTPException(status_code=502, detail=diagnostic) from None
    return {"slug": slug, "approachId": approach_id, "language": language,
            "policyVersion": LINKED_GUIDANCE_POLICY_VERSION, "generationId": str(uuid4()),
            "kind": kind, "isAiGenerated": provider.is_ai_generated,
            "notice": ("Starter code leaves work for you; the matching full answer stays hidden."
                       if kind == "linked" else "Offline mock starter code; its curated answer is separate."),
            "verification": verification, "usage": usage, **bundle}


UNAVAILABLE_DETAIL = "This problem is not available in the LeetCoach catalog yet."
APPROACH_UNAVAILABLE_DETAIL = (
    "This approach is not available for the requested LeetCoach problem."
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/api/problems/{slug}")
def get_problem_analysis(slug: str, response: Response, session: Session = Depends(get_session)):
    analysis = find_problem_analysis(session, slug)
    if analysis is None:
        raise HTTPException(status_code=404, detail=UNAVAILABLE_DETAIL)
    # Scope cached coaching to release, provider and teaching contract, without
    # exposing deployment configuration. Bump the contract for prompt changes.
    if BETA:
        coaching_headers(response, BETA)
    else:
        from dotenv import dotenv_values
        from app.database import BACKEND_DIR
        local = dotenv_values(BACKEND_DIR / ".env")
        catalog = repr(analysis)
        provider = os.environ.get("LEETCOACH_LLM_PROVIDER", local.get("LEETCOACH_LLM_PROVIDER"))
        model = os.environ.get("LEETCOACH_LLM_MODEL", local.get("LEETCOACH_LLM_MODEL"))
        revision = (catalog, provider, model, LINKED_GUIDANCE_POLICY_VERSION, "coaching-v2")
        response.headers["X-LeetCoach-Revision"] = hashlib.sha256(repr(revision).encode()).hexdigest()
    response.headers["Cache-Control"] = "no-store"
    return analysis


def metered_hints(request, problem_context, approach):
    context = {"problem": problem_context["problem"], "approach": approach}
    return billable(request, context, None, lambda _: generate_db_hints(context))


def generate_db_hints(context):
    try:
        provider = get_llm_provider()
        hints = validate_hints(provider.generate_hints(context))
    except ProviderConfigurationError:
        raise HTTPException(status_code=503, detail="Hint provider is not configured.")
    except ProviderUnavailableError as exc:
        observe({"kind": "failure", "stage": "provider"})
        raise provider_error(exc) from None
    except ProviderOutputError:
        observe({"kind": "failure", "stage": "validation"})
        raise HTTPException(status_code=502, detail="Hint provider returned invalid hints.")
    return {
        "slug": context["problem"]["slug"],
        "approachId": context["approach"]["id"],
        "hints": hints,
        "isAiGenerated": provider.is_ai_generated,
    }


@app.post("/api/problems/{slug}/hints")
@app.get("/api/problems/{slug}/hints")
def get_problem_hints(request: Request, slug: str, session: Session = Depends(get_session)):
    problem_context = find_hint_problem_context(session, slug)
    if problem_context is None:
        raise HTTPException(status_code=404, detail=UNAVAILABLE_DETAIL)
    approach = next(
        (item for item in problem_context["approaches"] if item["isPrimary"]), None
    )
    if approach is None:
        raise HTTPException(status_code=404, detail=APPROACH_UNAVAILABLE_DETAIL)
    session.close()
    return metered_hints(request, problem_context, approach)


@app.get("/api/problems/{slug}/related")
def get_problem_related(slug: str, session: Session = Depends(get_session)):
    related = find_related_problems(session, slug)
    if related is None:
        raise HTTPException(status_code=404, detail=UNAVAILABLE_DETAIL)
    return related


@app.post("/api/problems/{slug}/approaches/{approach_id}/hints")
@app.get("/api/problems/{slug}/approaches/{approach_id}/hints")
def get_problem_approach_hints(
    request: Request, slug: str, approach_id: str, session: Session = Depends(get_session)
):
    problem_context = find_hint_problem_context(session, slug)
    if problem_context is None:
        raise HTTPException(status_code=404, detail=UNAVAILABLE_DETAIL)
    approach = next(
        (item for item in problem_context["approaches"] if item["id"] == approach_id), None
    )
    if approach is None:
        raise HTTPException(status_code=404, detail=APPROACH_UNAVAILABLE_DETAIL)
    session.close()
    return metered_hints(request, problem_context, approach)


@legacy.post("/api/problems/{slug}/approaches/{approach_id}/solution")
def generate_problem_approach_solution(
    slug: str, approach_id: str, request: SolutionRequest,
    session: Session = Depends(get_session),
):
    analysis = find_problem_analysis(session, slug)
    if analysis is None:
        raise HTTPException(status_code=404, detail=UNAVAILABLE_DETAIL)
    if not any(approach["id"] == approach_id for approach in analysis["approaches"]):
        raise HTTPException(status_code=404, detail=APPROACH_UNAVAILABLE_DETAIL)
    language = request.language.lower()
    if language not in SUPPORTED_STARTER_LANGUAGES:
        raise HTTPException(status_code=400,
                            detail="Unsupported language. Supported languages: python, java, javascript, cpp.")
    context = find_problem_context(session, slug, approach_id, language)
    if context is None:
        raise HTTPException(status_code=404, detail="Full solution is not available for this approach yet.")
    try:
        provider = get_llm_provider()
    except ProviderConfigurationError:
        raise HTTPException(status_code=503, detail="Full solution provider is not configured.")
    except ProviderUnavailableError:
        raise HTTPException(status_code=503, detail="Full solution provider is temporarily unavailable.")
    try:
        solution = validate_solution(
            provider.generate_solution(context, language),
            context["problem"]["submissionTemplate"]["code"], language, slug=slug,
        )
    except ProviderUnavailableError:
        detail = ("No curated offline full solution exists for this approach. Configure Groq to generate one."
                  if not provider.is_ai_generated else
                  "Full solution provider is temporarily unavailable.")
        raise HTTPException(status_code=503, detail=detail)
    except ProviderOutputError:
        raise HTTPException(status_code=502, detail="Full solution provider returned invalid output.")
    return {
        "slug": slug, "approachId": approach_id, "language": language,
        "isAiGenerated": provider.is_ai_generated,
        "warning": ("Full solution revealed. Try solving the problem yourself before relying on this answer."
                    if provider.is_ai_generated else CURATED_MOCK_WARNING),
        **solution,
    }


@legacy.post("/api/problems/{slug}/approaches/{approach_id}/starter-code")
def get_problem_starter_code(
    slug: str, approach_id: str, request: StarterCodeRequest,
    session: Session = Depends(get_session),
):
    if os.environ.get("LEETCOACH_ENABLE_LEGACY_STARTER", "").lower() != "true":
        raise HTTPException(status_code=409, detail="Use the Starter Code batch endpoint. Policy 6 is disabled.")
    analysis = find_problem_analysis(session, slug)
    if analysis is None:
        raise HTTPException(status_code=404, detail=UNAVAILABLE_DETAIL)
    if not any(approach["id"] == approach_id for approach in analysis["approaches"]):
        raise HTTPException(status_code=404, detail=APPROACH_UNAVAILABLE_DETAIL)
    language = request.language.lower()
    if language not in SUPPORTED_STARTER_LANGUAGES:
        raise HTTPException(
            status_code=400,
            detail="Unsupported language. Supported languages: python, java, javascript, cpp.",
        )
    context = find_problem_context(session, slug, approach_id, language)
    if context is None:
        raise HTTPException(status_code=404, detail="Starter code is not available for this approach yet.")
    try:
        provider = get_llm_provider()
    except ProviderConfigurationError:
        raise HTTPException(status_code=503, detail="Starter code provider is not configured.")
    except ProviderUnavailableError:
        raise HTTPException(status_code=503, detail="Starter code provider is temporarily unavailable.")
    except ProviderOutputError:
        raise HTTPException(status_code=502, detail="Starter code provider returned invalid output.")
    used_fallback = False
    try:
        code = validate_starter_code(
            provider.generate_starter_code(context, language, request.level),
            context["problem"]["submissionTemplate"]["code"], language, request.level,
        )
    except (ProviderUnavailableError, ProviderOutputError) as exc:
        if not provider.is_ai_generated:
            if isinstance(exc, ProviderUnavailableError):
                raise HTTPException(status_code=503, detail="Starter code provider is temporarily unavailable.")
            raise HTTPException(status_code=502, detail="Starter code provider returned invalid output.")
        # A provider can return HTTP 200 but still produce unusable code. Keep
        # the student moving without accepting a changed signature or answer.
        diagnostic = failure_metadata(exc)
        logger.warning("Groq starter code rejected failure_stage=%s reason=%s fallback_used=true",
                       diagnostic["stage"], diagnostic["reason"])
        observe({"kind": "failure", **diagnostic})
        try:
            code = MockLLMProvider().generate_starter_code(context, language, request.level)
        except ProviderOutputError:
            raise HTTPException(status_code=502, detail="Starter code could not be generated.")
        used_fallback = True
    if provider.is_ai_generated and not used_fallback:
        observe({"kind": "accepted", "stage": "accepted", "reason": None})
    result = {
        "slug": slug, "approachId": approach_id, "language": language,
        "level": request.level, "levelName": STARTER_LEVEL_NAMES[request.level],
        "policyVersion": LEGACY_STARTER_CODE_POLICY_VERSION,
        "isAiGenerated": provider.is_ai_generated and not used_fallback,
        "code": code,
        "notice": (
            "AI starter code could not be used. This offline scaffold is still unfinished; "
            "complete its TODOs, or try AI generation again."
            if used_fallback else
            "Starter code, not a full solution. Complete the TODOs and replace the placeholder before running."
        ),
    }
    if used_fallback:
        result["usedFallback"] = True
    return result


@legacy.post("/api/problems/{slug}/approaches/{approach_id}/starter-code/batch")
def get_problem_starter_batch(
    slug: str, approach_id: str, request: StarterBatchRequest,
    session: Session = Depends(get_session),
):
    analysis = find_problem_analysis(session, slug)
    if analysis is None:
        raise HTTPException(status_code=404, detail=UNAVAILABLE_DETAIL)
    if not any(item["id"] == approach_id for item in analysis["approaches"]):
        raise HTTPException(status_code=404, detail=APPROACH_UNAVAILABLE_DETAIL)
    language = request.language.lower()
    if language not in SUPPORTED_STARTER_LANGUAGES:
        raise HTTPException(status_code=400, detail="Unsupported starter language.")
    context = find_problem_context(session, slug, approach_id, language)
    if context is None:
        raise HTTPException(status_code=404, detail="Submission template is not available.")
    # Context is plain data. Release the read connection before waiting for AI.
    session.close()
    try:
        model_context(context, language)  # Fail explicitly before a paid request.
        provider = get_llm_provider()
        batch = provider.generate_starter_batch(context, language)
        # API checks parse the submission without external compilers or execution.
        batch = validate_starter_batch(batch, context, language)
    except ProviderConfigurationError:
        raise HTTPException(status_code=503, detail="Starter code provider is not configured.")
    except (ProviderUnavailableError, ProviderOutputError) as exc:
        diagnostic = failure_metadata(exc)
        observe({"kind": "failure", **diagnostic})
        logger.warning("Starter batch rejected stage=%s reason=%s",
                       diagnostic["stage"], diagnostic["reason"])
        status = 503 if isinstance(exc, ProviderUnavailableError) else 502
        if diagnostic["stage"] == "context": status = 409
        raise HTTPException(status_code=status, detail={
            "message": "Starter code could not be generated. Please retry.",
            **diagnostic,
        })
    observe({"kind": "accepted", "stage": "accepted", "reason": None})
    return {"slug": slug, "approachId": approach_id, "language": language,
            "policyVersion": STARTER_CODE_POLICY_VERSION, "isAiGenerated": provider.is_ai_generated,
            "usedFallback": False,
            "notice": ("Starter code, not a full solution. Complete the TODOs before running."
                       if provider.is_ai_generated else
                       "Offline mock starter code. Complete the TODOs before running."),
            **batch}


if not BETA:
    from app.llm.mock_provider import MockLLMProvider
    from app.services.solution_service import CURATED_MOCK_WARNING
    app.include_router(legacy)
