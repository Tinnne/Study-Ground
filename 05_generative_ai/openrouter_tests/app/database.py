"""JSON file-based storage for contact submissions."""

import json
import logging

from app.config import settings
from app.models import ContactRecord

logger = logging.getLogger(__name__)


def load_contacts() -> list[dict]:
    """Load all contacts from the JSON file."""
    if not settings.CONTACTS_FILE.exists():
        return []

    try:
        with open(settings.CONTACTS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError) as exc:
        logger.warning("Failed to load contacts file: %s", exc)
        return []


def save_contact(contact: ContactRecord) -> None:
    """Append a contact record to the JSON file."""
    contacts = load_contacts()
    contacts.append(contact.model_dump())

    with open(settings.CONTACTS_FILE, "w", encoding="utf-8") as f:
        json.dump(contacts, f, indent=2, ensure_ascii=False)

    logger.info("Contact saved from %s", contact.email)


def get_all_contacts() -> list[dict]:
    """Return all saved contacts (for admin use)."""
    return load_contacts()
