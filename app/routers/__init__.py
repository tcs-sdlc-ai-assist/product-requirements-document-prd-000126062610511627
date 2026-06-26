"""Router package — re-exports all routers for convenient registration."""

from app.routers.health import router as health_router
from app.routers.tasks import router as task_router

__all__ = ["health_router", "task_router"]
