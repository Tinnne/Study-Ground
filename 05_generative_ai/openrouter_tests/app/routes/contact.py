"""Contact form submission and listing endpoints."""

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import JSONResponse

from app.config import settings
from app.database import get_all_contacts, save_contact
from app.dependencies import limiter, verify_api_key
from app.models import ContactRecord, ContactSubmission

router = APIRouter()


@router.post("/api/contact")
@limiter.limit(settings.CONTACT_RATE_LIMIT)
async def submit_contact(
    request: Request,
    name: str = Form(...),
    email: str = Form(...),
    subject: str = Form(...),
    message: str = Form(...),
):
    """Save a validated contact form submission to contacts.json."""
    # Validate with Pydantic
    try:
        contact_data = ContactSubmission(
            name=name,
            email=email,
            subject=subject,
            message=message,
        )
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

    # Create a record with timestamp and save
    record = ContactRecord.from_submission(contact_data)
    save_contact(record)

    return JSONResponse(
        content={"status": "ok", "message": "Message sent successfully!"},
        status_code=200,
    )


@router.get("/api/contacts")
async def list_contacts(request: Request):
    """Return all saved contacts (protected by API key)."""
    verify_api_key(request)
    contacts = get_all_contacts()
    return JSONResponse(content=contacts, status_code=200)
