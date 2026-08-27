"""Shared configuration loading for both Streamlit apps.

Reads environment variables from a `.env` file (if present) and exposes them
through a single ``Settings`` object. No secrets are hardcoded here — values
come exclusively from the environment.
"""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

# Load variables from a local .env file into the environment, if one exists.
# Real deployments may instead inject these via the platform's env config.
load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Application settings sourced from environment variables."""

    gemini_api_key: str | None = None
    supabase_url: str | None = None
    supabase_key: str | None = None
    database_url: str | None = None

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            gemini_api_key=os.getenv("GEMINI_API_KEY"),
            supabase_url=os.getenv("SUPABASE_URL"),
            supabase_key=os.getenv("SUPABASE_KEY"),
            database_url=os.getenv("DATABASE_URL"),
        )

    def is_configured(self) -> bool:
        """True when the core environment variables are present."""
        return all(
            [
                self.gemini_api_key,
                self.supabase_url,
                self.supabase_key,
                self.database_url,
            ]
        )


def get_settings() -> Settings:
    """Return application settings loaded from the environment."""
    return Settings.from_env()
