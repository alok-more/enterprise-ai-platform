"""
Health-check endpoints.

These routes exist to answer one question: "is the API process up and
responding to HTTP requests?" They intentionally do NOT touch the database,
Redis, or any external service yet — that comes in later milestones once
those dependencies exist. A health check that depends on things outside
the process is a *readiness* check, not a *liveness* check, and we'll add
that distinction explicitly in Milestone 3.
"""

from fastapi import APIRouter

from app.core.config import settings

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check() -> dict[str, str]:
    """
    Liveness check: confirms the process is running and able to handle
    requests. Returns 200 with a static payload — no I/O, no dependencies.
    """
    return {"status": "ok"}


@router.get("/version")
async def version() -> dict[str, str]:
    """Returns the current API version string."""
    return {"version": settings.APP_VERSION}
