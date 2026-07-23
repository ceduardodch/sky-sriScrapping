from __future__ import annotations

import pytest
from fastapi import HTTPException

from api.app.config import settings
from api.app.routers.clientes import verify_maestra


def test_verify_maestra_accepts_primary_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(settings, "maestra_api_key", "primary-key")
    monkeypatch.setattr(settings, "maestra_api_keys", [])

    verify_maestra("primary-key")


def test_verify_maestra_accepts_additional_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(settings, "maestra_api_key", "primary-key")
    monkeypatch.setattr(settings, "maestra_api_keys", ["jose-key"])

    verify_maestra("jose-key")


def test_verify_maestra_rejects_invalid_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(settings, "maestra_api_key", "primary-key")
    monkeypatch.setattr(settings, "maestra_api_keys", ["jose-key"])

    with pytest.raises(HTTPException) as exc_info:
        verify_maestra("invalid-key")

    assert exc_info.value.status_code == 403


def test_verify_maestra_requires_configuration(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(settings, "maestra_api_key", None)
    monkeypatch.setattr(settings, "maestra_api_keys", [])

    with pytest.raises(HTTPException) as exc_info:
        verify_maestra("any-key")

    assert exc_info.value.status_code == 503
