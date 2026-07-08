"""
Aggregates all v1 endpoint routers into a single router that main.py mounts.

Why this file exists: as we add auth, users, departments, documents, chats,
etc., each will get its own router in app/api/v1/endpoints/. Rather than
importing 20+ routers directly into main.py, main.py imports ONE router
from here. This file is the single place that knows the full list of v1
routes — main.py stays untouched as we add features.
"""

from fastapi import APIRouter

from app.api.v1.endpoints import health

api_router = APIRouter()

api_router.include_router(health.router)

# Future milestones will add lines like:
# api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
# api_router.include_router(users.router, prefix="/users", tags=["users"])
