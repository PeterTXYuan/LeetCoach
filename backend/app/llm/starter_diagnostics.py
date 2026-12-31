"""Safe starter failure metadata and opt-in, request-local evaluation observations."""
from contextvars import ContextVar
from typing import Callable

from groq import APIConnectionError, APIStatusError, APITimeoutError, RateLimitError

from app.llm.base import ProviderOutputError, ProviderUnavailableError, SUPPORTED_STARTER_LANGUAGES


# Beta observes bounded metrics. Only local evaluation opts into raw capture.
starter_observer: ContextVar[Callable[[dict], None] | None] = ContextVar(
    "starter_observer", default=None
)
starter_raw_capture: ContextVar[bool] = ContextVar("starter_raw_capture", default=False)


def observe(event: dict) -> None:
    observer = starter_observer.get()
    if observer is not None:
        observer(event)


def linked_log_fields(exc: Exception, language: str) -> dict:
    """Server only. Never serialize an exception, parser text, node or provider payload."""
    fields = {}
    if language in SUPPORTED_STARTER_LANGUAGES:
        fields["language"] = language
    if getattr(exc, "scope", None) in ("level1", "level2", "level3", "solution"):
        fields["output"] = exc.scope
    if getattr(exc, "category", None) in (
        "indentation", "nesting_limit", "delimiter", "unterminated_string",
        "invalid_character", "missing_token", "parse_error", "preprocessor",
    ):
        fields["syntaxCategory"] = exc.category
    line = getattr(exc, "line", None)
    if type(line) is int and 1 <= line <= 30001:
        fields["sourceLine"] = line
    return fields


def provider_reason(exc: Exception) -> str:
    """Classify by SDK exception type/status, never by exception message."""
    if isinstance(exc, (TimeoutError, APITimeoutError)):
        return "PROVIDER_TIMEOUT"
    if isinstance(exc, RateLimitError) or getattr(exc, "status_code", None) == 429:
        return "PROVIDER_RATE_LIMITED"
    if isinstance(exc, APIConnectionError):
        return "PROVIDER_TRANSPORT_ERROR"
    if isinstance(exc, APIStatusError):
        return "PROVIDER_HTTP_ERROR"
    return "UNKNOWN_FAILURE"


def failure_metadata(exc: Exception) -> dict:
    if isinstance(exc, ProviderUnavailableError):
        return {"stage": getattr(exc, "stage", "provider"),
                "reason": getattr(exc, "reason", "UNKNOWN_FAILURE"),
                "certainty": "confirmed" if hasattr(exc, "reason") else "unknown"}
    if isinstance(exc, ProviderOutputError):
        return {"stage": getattr(exc, "stage", "unknown"),
                "reason": getattr(exc, "reason", "UNKNOWN_FAILURE"),
                "certainty": "confirmed" if hasattr(exc, "reason") else "unknown"}
    return {"stage": "unknown", "reason": "UNKNOWN_FAILURE", "certainty": "unknown"}
