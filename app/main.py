"""
Application entrypoint.

This file's ONLY job is to construct the FastAPI app and mount routers.
It should never grow business logic, route handlers, or database code —
if you're tempted to add a route here, it belongs in
app/api/v1/endpoints/ instead.

Run locally with:
    uvicorn app.main:app --reload
"""

from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="ChatGPT + NotebookLM + Perplexity + internal wiki, built incrementally.",
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

app.include_router(api_router, prefix="/api/v1")
