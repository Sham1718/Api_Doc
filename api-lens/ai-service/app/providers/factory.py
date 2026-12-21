from functools import lru_cache

from app.core.config import Settings
from app.providers.base import LlmProvider
from app.providers.mock import MockProvider
from app.providers.openai_compatible import OpenAiCompatibleProvider


@lru_cache
def get_provider() -> LlmProvider:
    s = Settings()
    if s.provider == "openai_compatible":
        return OpenAiCompatibleProvider(s.base_url, s.api_key, s.model, s.timeout_seconds)
    return MockProvider(hallucinate=s.mock_hallucinate)
