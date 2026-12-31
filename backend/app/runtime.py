"""Read deployment configuration before database or provider initialization."""
from dataclasses import dataclass, field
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
    hosted: bool = False
    postgres_url: str = field(default="", repr=False)
    ledger_digest: str = ""


def read_beta_settings(env) -> BetaSettings | None:
    mode = env.get("LEETCOACH_ENV", "development")
    hosted = env.get("LEETCOACH_HOSTING") == "render" or env.get("RENDER") == "true"
    if env.get("LEETCOACH_HOSTING", "") not in ("", "render") or (hosted and mode != "beta"):
        raise ValueError("Render requires the beta runtime")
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
    dsn = env.get("LEETCOACH_AI_POSTGRES_URL", "")
    identity = env.get("LEETCOACH_AI_LEDGER_SHA256", "")
    if hosted and (proxy or env.get("LEETCOACH_AI_DB") or env.get("GROQ_BASE_URL")):
        raise ValueError("Render forbids proxy overrides, local accounting and provider overrides")
    if not hosted and (dsn or identity):
        raise ValueError("Hosted accounting requires LEETCOACH_HOSTING=render")
    limits = None
    if provider == "groq":
        if hosted:
            if env.get("LEETCOACH_LLM_MODEL") != "openai/gpt-oss-120b":
                raise ValueError("Unexpected Alpha model")
            if not dsn.startswith(("postgresql://", "postgres://")) or not re.fullmatch("[0-9a-f]{64}", identity):
                raise ValueError("Render AI requires a pinned PostgreSQL ledger")
        from app.cost_control import Limits, MIN_LINKED_COMPLETION
        limits = Limits.from_env(env, hosted=hosted)
        if hosted and (limits.max_input < limits.prompt_reserve
                       or limits.minute_tokens < limits.prompt_reserve + MIN_LINKED_COMPLETION):
            raise ValueError("Alpha limits must accommodate a complete linked request")
        if hosted and (limits.rpm > 10 or limits.daily_tokens > 200000
                       or limits.input_price < 330000 or limits.output_price < 710000):
            raise ValueError("Alpha budgets exceed free limits or understate shadow prices")
        if limits.db and limits.db.resolve() == catalog.resolve():
            raise ValueError("AI accounting requires separate writable storage")
    return BetaSettings(catalog, digest, "chrome-extension://" + extension, provider, limits,
                        str(ip_address(proxy)) if proxy else None, hosted, dsn, identity)


BETA = read_beta_settings(os.environ)
