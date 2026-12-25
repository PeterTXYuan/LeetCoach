"""Read deployment configuration before database or provider initialization."""
from dataclasses import dataclass
from ipaddress import ip_address
import os
from pathlib import Path
import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.cost_control import Limits


@dataclass(frozen=True)
class BetaSettings:
    catalog: Path
    digest: str
    origin: str
    provider: str
    limits: "Limits | None" = None
    trusted_proxy: str | None = None


def read_beta_settings(env) -> BetaSettings | None:
    mode = env.get("LEETCOACH_ENV", "development")
    if mode == "development":
        return None
    if mode != "beta":
        raise ValueError("LEETCOACH_ENV must be development or beta")
    catalog = Path(env.get("LEETCOACH_RELEASE_DB", ""))
    digest = env.get("LEETCOACH_RELEASE_SHA256", "")
    extension = env.get("LEETCOACH_EXTENSION_ID", "")
    provider = env.get("LEETCOACH_LLM_PROVIDER", "off")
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
    proxy = env.get("LEETCOACH_TRUSTED_PROXY_IP")
    limits = None
    if provider == "groq":
        from app.cost_control import Limits
        limits = Limits.from_env(env)
        if limits.db.resolve() == catalog.resolve():
            raise ValueError("AI accounting requires separate writable storage")
    return BetaSettings(catalog, digest, "chrome-extension://" + extension, provider, limits,
                        str(ip_address(proxy)) if proxy else None)


BETA = read_beta_settings(os.environ)
