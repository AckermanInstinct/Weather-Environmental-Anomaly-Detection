from app.core.config import Settings


def test_settings_read_environment(monkeypatch) -> None:
    monkeypatch.setenv("APP_ENV", "testing")

    settings = Settings(_env_file=None)

    assert settings.app_env == "testing"
