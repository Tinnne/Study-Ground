"""Shared dependencies for routes (rate limiter, auth)."""

from fastapi import HTTPException, Request
from slowapi import Limiter
from slowapi.util import get_remote_address

from app.config import settings

# Shared rate limiter instance
limiter = Limiter(key_func=get_remote_address)


def verify_api_key(request: Request) -> None:
    """Verify API key from X-API-Key header or api_key query parameter."""
    if not settings.has_api_key:
        raise HTTPException(
            status_code=403,
            detail="Access to this endpoint is not configured. Set API_KEY environment variable to enable it.",
        )

    api_key = request.headers.get("X-API-Key") or request.query_params.get("api_key")
    if not api_key or api_key != settings.API_KEY:
        raise HTTPException(status_code=403, detail="Invalid or missing API key")
