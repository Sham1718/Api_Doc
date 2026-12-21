"""
Talks to ANY provider that supports the OpenAI-style POST {base_url}/chat/completions
(Groq, Gemini's OpenAI-compatible endpoint, OpenRouter, Ollama, ...).
Only three settings are needed: base_url, api_key, model.
"""
import httpx

from app.core.errors import InvalidModelOutput, ProviderRateLimit, ProviderTimeout, ProviderUnavailable


class OpenAiCompatibleProvider:
    def __init__(self, base_url: str, api_key: str, model: str, timeout_seconds: float = 60) -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.model = model
        self.timeout = timeout_seconds

    def complete(self, system: str, user: str, max_tokens: int) -> str:
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        body = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "temperature": 0.2,
            "max_tokens": max_tokens,
        }
        try:
            response = httpx.post(f"{self.base_url}/chat/completions", json=body, headers=headers, timeout=self.timeout)
        except httpx.TimeoutException:
            raise ProviderTimeout()
        except httpx.HTTPError:
            raise ProviderUnavailable()

        if response.status_code == 429:
            raise ProviderRateLimit()
        if response.status_code >= 400:
            raise ProviderUnavailable()  # never forward the provider's raw error text (may contain secrets)
        try:
            return response.json()["choices"][0]["message"]["content"]
        except (KeyError, IndexError, ValueError):
            raise InvalidModelOutput()
