"""Routes for serving the frontend static files."""

from fastapi import APIRouter
from fastapi.responses import HTMLResponse, Response

from app.config import settings

router = APIRouter()


@router.get("/", response_class=HTMLResponse)
async def index():
    """Serve the main HTML page."""
    html_path = settings.FRONTEND_DIR / "index.html"
    with open(html_path, "r", encoding="utf-8") as f:
        return f.read()


@router.get("/styles.css")
async def serve_css():
    """Serve the CSS file at root level."""
    css_path = settings.FRONTEND_DIR / "styles.css"
    with open(css_path, "r", encoding="utf-8") as f:
        return Response(content=f.read(), media_type="text/css")


@router.get("/script.js")
async def serve_js():
    """Serve the JS file at root level."""
    js_path = settings.FRONTEND_DIR / "script.js"
    with open(js_path, "r", encoding="utf-8") as f:
        return Response(content=f.read(), media_type="application/javascript")
