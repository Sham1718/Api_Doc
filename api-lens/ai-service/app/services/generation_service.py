"""The AI pipeline: prompt -> provider -> clean -> validate -> retry once -> result."""
import re

from pydantic import ValidationError

from app.core.errors import InvalidModelOutput
from app.providers.base import LlmProvider
from app.schemas.generation import AiResult, GenerateRequest
from app.services.prompt_builder import build_prompts

MAX_ATTEMPTS = 2


def _strip_code_fences(text: str) -> str:
    text = text.strip()
    match = re.match(r"^```(?:json)?\s*(.*?)\s*```$", text, re.DOTALL)
    return match.group(1) if match else text


def generate_documentation(request: GenerateRequest, provider: LlmProvider) -> AiResult:
    system, user = build_prompts(request)
    for attempt in range(MAX_ATTEMPTS):
        raw = provider.complete(system, user, request.options.max_output_tokens)
        try:
            return AiResult.model_validate_json(_strip_code_fences(raw))
        except ValidationError:
            # Tell the model its last answer was unusable, then try once more.
            user += "\n\nYour previous reply was not valid JSON for the schema. Reply with ONLY the JSON object."
    raise InvalidModelOutput()
