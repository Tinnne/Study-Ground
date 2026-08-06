"""Application configuration management."""

import os
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Settings:
    """Application settings loaded from environment variables."""

    # App metadata
    APP_TITLE: str = "Portfolio Contact API"
    APP_VERSION: str = "1.0.0"

    # File paths
    CONTACTS_FILE: Path = field(
        default_factory=lambda: Path(os.getenv("CONTACTS_FILE", "contacts.json"))
    )
    FRONTEND_DIR: Path = field(default_factory=lambda: Path("frontend"))

    # CORS
    CORS_ORIGINS: str = field(
        default_factory=lambda: os.getenv(
            "CORS_ORIGINS", "http://localhost:8000,http://127.0.0.1:8000"
        )
    )

    # API key for protected endpoints
    API_KEY: str = field(default_factory=lambda: os.getenv("API_KEY", ""))

    # Rate limiting
    CONTACT_RATE_LIMIT: str = "5/minute"

    @property
    def cors_origins(self) -> list[str]:
        """Parse CORS_ORIGINS into a list."""
        return [
            origin.strip() for origin in self.CORS_ORIGINS.split(",") if origin.strip()
        ]

    @property
    def has_api_key(self) -> bool:
        """Check if an API key is configured."""
        return bool(self.API_KEY)


settings = Settings()
