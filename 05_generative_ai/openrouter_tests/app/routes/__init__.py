"""Route aggregation."""

from fastapi import APIRouter

from app.routes.contact import router as contact_router
from app.routes.frontend import router as frontend_router
from app.routes.health import router as health_router

# Main router that includes all sub-routers
router = APIRouter()

router.include_router(frontend_router)
router.include_router(health_router)
router.include_router(contact_router)
