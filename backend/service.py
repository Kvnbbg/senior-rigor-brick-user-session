"""Isolated business logic for session retrieval.

Pure functions, no side effects in the core path. Easy to unit test.
"""

from datetime import datetime, timedelta
from typing import Optional

from .models import SessionStatus, UserSession


class SessionNotFoundError(Exception):
    """Raised when a user has no active session record."""
    pass


def get_user_session(user_id: str, now: Optional[datetime] = None) -> UserSession:
    """Retrieve (or construct) a sealed UserSession for the given user.

    In a real system this would query the DB. Here we use a deterministic
    mock so the function remains pure and fully testable.
    """
    if not user_id or not user_id.strip():
        raise ValueError("user_id must be a non-empty string")

    current = now or datetime.utcnow()

    # Deterministic mock logic for demonstration of sealed models
    if user_id == "admin-kevin":
        return UserSession(
            user_id=user_id,
            status=SessionStatus.ACTIVE,
            expires_at=current + timedelta(hours=8),
            last_activity=current - timedelta(minutes=5),
            roles=["admin", "editor"],
        )
    if user_id == "guest":
        return UserSession(
            user_id=user_id,
            status=SessionStatus.PENDING,
            roles=[],
        )
    if user_id == "expired-user":
        return UserSession(
            user_id=user_id,
            status=SessionStatus.EXPIRED,
            expires_at=current - timedelta(hours=1),
            roles=["viewer"],
        )

    raise SessionNotFoundError(f"No session found for user_id={user_id}")
