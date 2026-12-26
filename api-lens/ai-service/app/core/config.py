"""All settings come from environment variables (see .env.example). No secrets in code."""
import os


class Settings:
    def __init__(self) -> None:
        self.provider = os.getenv("LLM_PROVIDER","openai_compatible")  # "mock" or "openai_compatible"
        self.base_url = os.getenv("LLM_BASE_URL", "")       # e.g. https://api.groq.com/openai/v1
        self.api_key = os.getenv("LLM_API_KEY", "")
        self.model = os.getenv("LLM_MODEL", "")
        self.timeout_seconds = float(os.getenv("LLM_TIMEOUT_SECONDS", "60"))
        self.mock_hallucinate = os.getenv("MOCK_HALLUCINATE", "false").lower() == "true"
