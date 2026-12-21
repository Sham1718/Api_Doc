"""
Pydantic models = the shape of the JSON that Java and Python agree on.
They match API_CONTRACTS section "POST /internal/v1/generate" (contractVersion 1).
Python names are snake_case; JSON names are camelCase (alias_generator does the conversion).
extra="forbid" means unknown fields are rejected.
"""
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel


class ApiModel(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True, extra="forbid")


# ---------- request: what Java sends (facts about ONE endpoint) ----------
class ParameterFact(ApiModel):
    name: str = Field(max_length=200)
    location: str = Field(alias="in")  # path | query | header | cookie
    required: bool = False
    schema_: dict[str, Any] | None = Field(default=None, alias="schema")
    description: str | None = Field(default=None, max_length=5000)
    source_pointer: str


class RequestBodyFact(ApiModel):
    required: bool = False
    content_types: list[str] = []
    schema_summary: dict[str, Any] | None = None
    description: str | None = Field(default=None, max_length=5000)
    source_pointer: str


class ResponseFact(ApiModel):
    status_code: str
    description: str | None = Field(default=None, max_length=5000)
    content_types: list[str] = []
    schema_summary: dict[str, Any] | None = None
    source_pointer: str


class ServerFact(ApiModel):
    url: str
    source_pointer: str


class OperationFact(ApiModel):
    method: str
    path: str
    summary: str | None = Field(default=None, max_length=1000)
    description: str | None = Field(default=None, max_length=10000)
    parameters: list[ParameterFact] = Field(default=[], max_length=100)
    request_body: RequestBodyFact | None = None
    responses: list[ResponseFact] = Field(default=[], max_length=50)
    servers: list[ServerFact] = []
    security: list[dict[str, Any]] = []


class GenerationOptions(ApiModel):
    include_curl: bool = True
    include_test_suggestions: bool = True
    style: str = "concise"
    max_output_tokens: int = Field(default=1800, ge=100, le=4000)


class GenerateRequest(ApiModel):
    contract_version: Literal["1"]
    request_id: str
    operation: OperationFact
    options: GenerationOptions = GenerationOptions()


# ---------- result: what the AI must produce ----------
class ParameterExplanation(ApiModel):
    name: str
    location: str
    explanation: str
    source_pointer: str | None = None


class ResponseExplanation(ApiModel):
    status_code: str
    explanation: str
    source_pointer: str | None = None


class TestSuggestion(ApiModel):
    title: str
    rationale: str
    expected_outcome: str
    basis: Literal["source", "inferred"]


class AiResult(ApiModel):
    summary: str
    purpose_explanation: str
    parameter_explanations: list[ParameterExplanation] = []
    request_body_explanation: str | None = None
    response_explanations: list[ResponseExplanation] = []
    curl_explanation: str | None = None
    test_suggestions: list[TestSuggestion] = []
    missing_information: list[str] = []
    unverified_suggestions: list[str] = []


class GenerateResponse(ApiModel):
    contract_version: Literal["1"] = "1"
    request_id: str
    result: AiResult
    provider_usage: dict[str, Any] | None = None
