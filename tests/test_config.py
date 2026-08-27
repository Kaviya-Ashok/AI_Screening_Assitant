"""Smoke tests for the shared configuration layer."""

from services.config import Settings, get_settings


def test_settings_from_env_reads_variables(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "k")
    monkeypatch.setenv("SUPABASE_URL", "https://example.supabase.co")
    monkeypatch.setenv("SUPABASE_KEY", "s")
    monkeypatch.setenv("DATABASE_URL", "postgresql+psycopg2://u:p@h:5432/db")

    settings = Settings.from_env()

    assert settings.gemini_api_key == "k"
    assert settings.supabase_url == "https://example.supabase.co"
    assert settings.supabase_key == "s"
    assert settings.database_url == "postgresql+psycopg2://u:p@h:5432/db"
    assert settings.is_configured() is True


def test_is_configured_false_when_missing(monkeypatch):
    for var in ("GEMINI_API_KEY", "SUPABASE_URL", "SUPABASE_KEY", "DATABASE_URL"):
        monkeypatch.delenv(var, raising=False)

    assert Settings.from_env().is_configured() is False


def test_get_settings_returns_settings_instance():
    assert isinstance(get_settings(), Settings)
