"""Private beta gates. Imported only by the beta server process."""
from ipaddress import ip_address, ip_network
import hashlib
import json
import logging
import os
import re
from time import monotonic

from fastapi import Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from app.cost_control import Ledger
from app.llm.base import LINKED_GUIDANCE_POLICY_VERSION
from app.llm.starter_diagnostics import starter_observer
from app.runtime import BetaSettings

logger = logging.getLogger("uvicorn.error")
REVISION = "0003"


def _identity(path):
    stat = path.stat()
    return stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns


class ReleaseGate:
    """Verify the immutable artifact once, then detect replacement until restart."""

    def __init__(self, engine, settings: BetaSettings):
        self.path = settings.catalog
        self.engine = engine
        self.identity = None
        try:
            identity = _identity(self.path)
            with self.path.open("rb") as source:
                if hashlib.file_digest(source, "sha256").hexdigest() != settings.digest:
                    return
            with engine.connect() as connection:
                sql = connection.exec_driver_sql
                if (sql("PRAGMA integrity_check").scalars().all() != ["ok"]
                        or sql("PRAGMA foreign_key_check").first()
                        or sql("SELECT version_num FROM alembic_version").scalars().all() != [REVISION]
                        or sql("SELECT count(*) FROM problems").scalar() != 1005
                        or sql("SELECT count(*) FROM approaches").scalar() != 1400
                        or sql("SELECT count(*) FROM problem_submission_templates").scalar() != 4020
                        or sql("SELECT count(DISTINCT problem_id) FROM approaches WHERE is_primary").scalar() != 1005
                        or sql("SELECT count(*) FROM approaches WHERE is_primary").scalar() != 1005):
                    return
            self.identity = identity
        except (OSError, SQLAlchemyError):
            logger.error("Beta catalog unavailable")

    def current(self):
        try:
            return (self.identity is not None and self.identity == _identity(self.path)
                    and not any(self.path.with_name(self.path.name + suffix).exists()
                                for suffix in ("-wal", "-journal", "-shm")))
        except OSError:
            return False

    def ready(self):
        if not self.current():
            return False
        try:
            with self.engine.connect() as connection:
                return connection.exec_driver_sql("SELECT version_num FROM alembic_version").scalar() == REVISION
        except SQLAlchemyError:
            return False


def coaching_headers(response, settings):
    # An off deployment may omit the model. The independent contract digest
    # lets clients retain previously verified guidance for this same release.
    contract = (settings.digest, LINKED_GUIDANCE_POLICY_VERSION, "coaching-v2")
    revision = (settings.digest, "groq", os.environ.get("LEETCOACH_LLM_MODEL"), *contract[1:])
    response.headers["X-LeetCoach-Revision"] = hashlib.sha256(repr(revision).encode()).hexdigest()
    response.headers["X-LeetCoach-Contract"] = hashlib.sha256(repr(contract).encode()).hexdigest()
    response.headers["X-LeetCoach-AI"] = settings.provider


def configure_beta(app, engine, settings: BetaSettings):
    gate = ReleaseGate(engine, settings)
    if settings.limits:
        app.state.ledger = Ledger(settings.limits)
    traffic = TrafficGuard()
    if not gate.current():
        logger.error("Beta catalog failed verification. Check release and restart.")

    @app.get("/ready")
    def readiness():
        if not gate.ready():
            return JSONResponse({"status": "unavailable"}, status_code=503)
        return {"status": "ready", "ai": settings.provider}

    @app.get("/api/ai/availability")
    def ai_availability(request: Request, response: Response, quota: bool = False):
        # Private application traffic, subject to the normal origin, catalog
        # and network gates. Ordinary provider checks need no ledger access.
        coaching_headers(response, settings)
        result = {"ai": settings.provider}
        if quota and settings.provider == "groq":
            result["quota"] = app.state.ledger.availability(request.state.network, request.state.install)
        return result

    @app.exception_handler(RequestValidationError)
    async def invalid_request(request, exc):
        return JSONResponse({"detail": "Invalid request"}, status_code=422)

    @app.middleware("http")
    async def beta_boundary(request: Request, call_next):
        started = monotonic()
        metrics = {}

        def record(event):
            if event["kind"] in ("linked_usage", "hint_usage"):
                for key in ("promptTokens", "completionTokens", "totalTokens"):
                    if type(event.get(key)) is int:
                        metrics[key] = event[key]
            if event["kind"] == "admission":
                metrics["admission"] = event["reason"]
            if event["kind"] == "quality" and type(event.get("warnings")) is int:
                metrics["warnings"] = event["warnings"]
            if event["kind"] == "failure":
                stage = event.get("stage")
                metrics["failure"] = stage if stage in ("provider", "response", "validation", "verification") else "other"
            if event["kind"] == "verification" and event.get("status") in ("PASS", "FAIL", "NOT_RUN"):
                metrics["verification"] = event["status"]

        token = starter_observer.set(record)
        try:
            denied = _reject_request(request, settings.origin, gate)
            if denied is None and request.url.path not in ("/health", "/ready"):
                denied = traffic.check(request, settings)
            response = denied if denied is not None else await call_next(request)
        except Exception:
            # No exception messages, tracebacks, paths, headers or generated content in service logs.
            response = JSONResponse({"detail": "Service error"}, status_code=500)
        finally:
            starter_observer.reset(token)
        response.headers["Cache-Control"] = "no-store"
        endpoint = request.scope.get("endpoint")
        logger.info(json.dumps({"route": getattr(endpoint, "__name__", "unmatched"),
                                "status": response.status_code,
                                "ms": round((monotonic() - started) * 1000), **metrics}))
        return response

    app.add_middleware(CORSMiddleware, allow_origins=[settings.origin],
                       allow_methods=["GET", "POST"], allow_headers=["Content-Type", "X-LeetCoach-Install"],
                       expose_headers=["Retry-After", "X-LeetCoach-Revision",
                                       "X-LeetCoach-Contract", "X-LeetCoach-AI"])


class TrafficGuard:
    """Cheap per-worker flood protection, separate from durable AI accounting.

    Accessed only by the async middleware, without an await between checks.
    """
    def __init__(self):
        self.window = -1
        self.counts = {}

    def check(self, request, settings):
        peer = request.client.host if request.client else ""
        if settings.trusted_proxy and peer == settings.trusted_proxy:
            addresses = request.headers.getlist("x-real-ip")
            peer = addresses[0] if len(addresses) == 1 else ""
        try:
            address = ip_address(peer)
        except ValueError:
            return JSONResponse({"detail": "Client address unavailable"}, status_code=403)
        if address.version == 6:
            address = address.ipv4_mapped or ip_network((address, 64), strict=False).network_address
        request.state.network = str(address)
        static = request.method == "GET" and re.fullmatch(
            r"/api/problems/[a-z0-9-]+(?:/related)?", request.url.path) is not None
        now = int(monotonic())
        if self.window != now // 60:
            self.window = now // 60
            self.counts.clear()
        # Bound key growth even if a caller can change addresses.
        key = (static, address)
        if self.counts.get(static, 0) >= 1200 or self.counts.get(key, 0) >= 120:
            return JSONResponse({"detail": {"reason": "REQUEST_LIMIT"}}, status_code=429,
                                headers={"Retry-After": str(60 - now % 60)})
        self.counts[static] = self.counts.get(static, 0) + 1
        self.counts[key] = self.counts.get(key, 0) + 1
        handles = request.headers.getlist("x-leetcoach-install")
        if handles and (len(handles) != 1 or not re.fullmatch("[0-9a-f]{32}", handles[0])):
            return JSONResponse({"detail": "Invalid client handle"}, status_code=400)
        request.state.install = handles[0] if handles else None
        return None


def _reject_request(request, origin, gate):
    # Some extension GETs omit Origin. The private ingress must enforce access independently.
    if request.headers.getlist("origin") not in ([], [origin]):
        return JSONResponse({"detail": "Origin denied"}, status_code=403)
    path = request.url.path
    if path in ("/health", "/ready"):
        return None
    if not gate.current():
        return JSONResponse({"detail": "Catalog unavailable"}, status_code=503)
    if request.method == "POST":
        length = request.headers.get("content-length", "")
        if not re.fullmatch("[0-9]{1,4}", length) or int(length) > 1024:
            return JSONResponse({"detail": "Bounded request required"}, status_code=413)
    if any(len(part) > 255 or not re.fullmatch("[a-z0-9-]+", part) for part in path.split("/") if part):
        return JSONResponse({"detail": "Unknown path"}, status_code=404)
    return None
