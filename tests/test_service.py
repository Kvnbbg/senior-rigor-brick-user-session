"""Minimal but exhaustive unit tests for the sealed session brick.

Run with: pytest tests/ -v
Must be 100% green before any commit.
"""

from datetime import datetime, timedelta

import pytest
from pydantic import ValidationError

from backend.models import SessionStatus, UserSession
from backend.service import SessionNotFoundError, get_user_session


def test_active_session_is_sealed_and_frozen():
    session = get_user_session("admin-kevin")
    assert session.user_id == "admin-kevin"
    assert session.status is SessionStatus.ACTIVE
    assert "admin" in session.roles

    # Frozen: mutation must fail
    with pytest.raises(ValidationError):
        session.status = SessionStatus.REVOKED  # type: ignore[misc]


def test_extra_fields_are_rejected():
    with pytest.raises(ValidationError):
        UserSession(
            user_id="test",
            status=SessionStatus.ACTIVE,
            unexpected_field="nope",  # type: ignore[call-arg]
        )


def test_roles_are_normalized():
    session = UserSession(
        user_id="test",
        status=SessionStatus.ACTIVE,
        roles=["  ADMIN  ", "Editor", ""],
    )
    assert session.roles == ["admin", "editor"]


def test_expired_user():
    session = get_user_session("expired-user")
    assert session.status is SessionStatus.EXPIRED
    assert session.expires_at is not None
    assert session.expires_at < datetime.utcnow()


def test_unknown_user_raises():
    with pytest.raises(SessionNotFoundError):
        get_user_session("does-not-exist")


def test_empty_user_id_raises():
    with pytest.raises(ValueError):
        get_user_session("")
    with pytest.raises(ValueError):
        get_user_session("   ")


def test_guest_pending():
    session = get_user_session("guest")
    assert session.status is SessionStatus.PENDING
    assert session.roles == []
