from typing import Annotated

from fastapi import Depends, FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.config import Settings, get_settings
from app.exceptions import DocumentNotFoundError
from app.routers import documents

app = FastAPI(title=get_settings().app_name)


app.include_router(documents.router)


@app.exception_handler(DocumentNotFoundError)
async def document_not_found_error_handler(
    request: Request, error: DocumentNotFoundError
) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND, content={"detail": "Document not found"}
    )


@app.get("/health")
async def healthcheck(
    settings: Annotated[Settings, Depends(get_settings)],
) -> dict[str, str]:
    return {"status": "ok", "environment": settings.environment}
