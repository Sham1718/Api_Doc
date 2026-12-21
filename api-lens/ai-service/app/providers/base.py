from typing import Protocol


class LlmProvider(Protocol):
    """Anything that can turn (system prompt, user prompt) into raw text. Mock and real LLMs both fit."""

    def complete(self, system: str, user: str, max_tokens: int) -> str: ...
