from fastapi import FastAPI,Request
from fastapi.responses import JSONResponse

from app.api.routes.generate import router
from app.core.errors import AiServiceError

app = FastAPI(title="API Lens AI Service")
app.include_router(router)


@app.get("/internal/v1/health")
def health() -> dict:
    return {"status": "UP"}

@app.exception_handler(AiServiceError)
def handle_ai_error(_:Request, exc:AiServiceError)->JSONResponse:
    return JSONResponse(
        status_code=exc.http_status,
        content={"error": {"code": exc.code, "message": exc.message, "retryable": exc.retryable}},
    )
