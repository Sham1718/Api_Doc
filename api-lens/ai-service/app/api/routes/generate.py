from fastapi import APIRouter, Depends

from app.providers.base import LlmProvider
from app.providers.factory import get_provider
from app.schemas.generation import GenerateRequest, GenerateResponse
from app.services.generation_service import generate_documentation

router = APIRouter(prefix="/internal/v1")


@router.get("/health")
def health() -> dict:
    return {"status": "UP"}


# A normal "def" (not async) so FastAPI runs it in a worker thread; our provider call is blocking.
@router.post("/generate", response_model=GenerateResponse, response_model_by_alias=True)
def generate(request: GenerateRequest, provider: LlmProvider = Depends(get_provider)) -> GenerateResponse:
    result = generate_documentation(request, provider)
    return GenerateResponse(request_id=request.request_id, result=result)
