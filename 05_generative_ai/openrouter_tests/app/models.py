"""Pydantic models for request validation."""

from datetime import datetime, timezone

from pydantic import BaseModel, EmailStr, field_validator


class ContactSubmission(BaseModel):
    """Validated contact form submission."""

    name: str
    email: EmailStr
    subject: str
    message: str

    @field_validator("name")
    @classmethod
    def name_not_empty(cls, v: str) -> str:
        stripped = v.strip()
        if not stripped:
            raise ValueError("Name cannot be empty")
        if len(stripped) > 100:
            raise ValueError("Name must be 100 characters or fewer")
        return stripped

    @field_validator("subject")
    @classmethod
    def subject_not_empty(cls, v: str) -> str:
        stripped = v.strip()
        if not stripped:
            raise ValueError("Subject cannot be empty")
        if len(stripped) > 200:
            raise ValueError("Subject must be 200 characters or fewer")
        return stripped

    @field_validator("message")
    @classmethod
    def message_not_empty(cls, v: str) -> str:
        stripped = v.strip()
        if not stripped:
            raise ValueError("Message cannot be empty")
        if len(stripped) > 5000:
            raise ValueError("Message must be 5000 characters or fewer")
        return stripped


class ContactRecord(ContactSubmission):
    """A contact submission with a timestamp."""

    created_at: str

    @classmethod
    def from_submission(cls, submission: ContactSubmission) -> "ContactRecord":
        """Create a ContactRecord from a validated submission."""
        return cls(
            name=submission.name,
            email=submission.email,
            subject=submission.subject,
            message=submission.message,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
