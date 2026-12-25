"""Read deployment configuration before database or provider initialization."""
from dataclasses import dataclass
import os
from pathlib import Path
import re


@dataclass(frozen=True)
class BetaSettings:
    catalog: Path
    digest: str
    origin: str
    provider: str


def read_beta_settings(env) -> BetaSettings | None:
    mode = env.get("LEETCOACH_ENV", "development")
    if mode == "development":
        return None
    if mode != "beta":
        raise ValueError("LEETCOACH_ENV must be development or beta")
    catalog = Path(env.get("LEETCOACH_RELEASE_DB", ""))
    digest = env.get("LEETCOACH_RELEASE_SHA256", "")
    extension = env.get("LEETCOACH_EXTENSION_ID", "")
    provider = env.get("LEETCOACH_LLM_PROVIDER", "")
    if env.get("LEETCOACH_DATABASE_URL") or not catalog.is_absolute():
        raise ValueError("Beta requires an absolute LEETCOACH_RELEASE_DB and no development URL")
    if not re.fullmatch("[0-9a-f]{64}", digest):
        raise ValueError("Expected a trusted lowercase LEETCOACH_RELEASE_SHA256")
    if not re.fullmatch("[a-p]{32}", extension):
        raise ValueError("Expected one Chrome LEETCOACH_EXTENSION_ID")
    if env.get("LEETCOACH_ENABLE_LEGACY_STARTER", "false") != "false":
        raise ValueError("Legacy routes are forbidden in beta")
    if provider not in ("off", "groq"):
        raise ValueError("Explicitly configure beta AI as off or groq")
    if provider == "groq" and not all(env.get(k, "").strip() for k in ("GROQ_API_KEY", "LEETCOACH_LLM_MODEL")):
        raise ValueError("Beta AI requires a model and provider credential")
    return BetaSettings(catalog, digest, "chrome-extension://" + extension, provider)


BETA = read_beta_settings(os.environ)
