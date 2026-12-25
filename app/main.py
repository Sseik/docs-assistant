from typing import Annotated

from fastapi import Depends, FastAPI

from app.config import Settings, get_settings
from app.routers import documents

app = FastAPI(title=get_settings().app_name)


app.include_router(documents.router)


@app.get("/health")
async def healthcheck(
    settings: Annotated[Settings, Depends(get_settings)],
) -> dict[str, str]:
    return {"status": "ok", "environment": settings.environment}
