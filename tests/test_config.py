"""
Tests for app.core.config.Settings.

These are intentionally simple right now — there's not much to test until
we add secrets and multiple environments in later milestones. The goal
here is just to prove the settings object loads without error and has
sane types.
"""

from app.core.config import get_settings


def test_settings_load_without_error() -> None:
    settings = get_settings()

    assert settings.APP_NAME
    assert settings.APP_VERSION


def test_settings_have_correct_types() -> None:
    settings = get_settings()

    assert isinstance(settings.DEBUG, bool)
    assert isinstance(settings.PORT, int)


def test_settings_are_cached() -> None:
    """get_settings() should return the SAME object on repeated calls."""
    first_call = get_settings()
    second_call = get_settings()

    assert first_call is second_call
