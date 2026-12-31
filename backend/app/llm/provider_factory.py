"""Environment-only LLM provider configuration."""
import os

from dotenv import load_dotenv

from app.database import BACKEND_DIR
from app.runtime import BETA
from app.llm.base import LINKED_OUTPUT_LIMIT, LLMProvider, ProviderConfigurationError
from app.llm.groq_provider import GroqLLMProvider


def get_llm_provider(*, linked_limit=LINKED_OUTPUT_LIMIT) -> LLMProvider:
    if BETA:
        provider = BETA.provider
        if provider == "off":
            raise ProviderConfigurationError("AI is disabled")
    else:
        load_dotenv(BACKEND_DIR / ".env", override=False)
        provider = os.environ.get("LEETCOACH_LLM_PROVIDER", "").strip().lower()
    if provider == "mock":
        from app.llm.mock_provider import MockLLMProvider
        return MockLLMProvider()
    if provider == "groq":
        api_key = os.environ.get("GROQ_API_KEY", "").strip()
        model = os.environ.get("LEETCOACH_LLM_MODEL", "").strip()
        if not api_key:
            raise ProviderConfigurationError("GROQ_API_KEY is required for the Groq provider")
        if not model:
            raise ProviderConfigurationError("LEETCOACH_LLM_MODEL is required for the Groq provider")
        return GroqLLMProvider(api_key=api_key, model=model, linked_limit=linked_limit)
    raise ProviderConfigurationError("Unknown LEETCOACH_LLM_PROVIDER")
