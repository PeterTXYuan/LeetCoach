"""Private beta gates. Imported only by the beta server process."""
import hashlib
import json
import logging
import re
from time import monotonic

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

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


def configure_beta(app, engine, settings: BetaSettings):
    gate = ReleaseGate(engine, settings)
    if not gate.current():
        logger.error("Beta catalog failed verification. Check release and restart.")

    @app.get("/ready")
    def readiness():
        if not gate.ready():
            return JSONResponse({"status": "unavailable"}, status_code=503)
        return {"status": "ready", "ai": settings.provider}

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
                       allow_methods=["GET", "POST"], allow_headers=["Content-Type"],
                       expose_headers=["Retry-After"])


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
