"""Strictly typed, sealed data models for User Session.

All models use Pydantic v2 with extra='forbid' to prevent unexpected fields.
This creates an étanche (sealed) boundary: invalid data is rejected at the edge.
"""

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator


class SessionStatus(str, Enum):
    """Exhaustive session statuses. No free strings allowed."""
    ACTIVE = "active"
    EXPIRED = "expired"
    REVOKED = "revoked"
    PENDING = "pending"


class UserSession(BaseModel):
    """Sealed user session model.

    Config: extra='forbid' → any unexpected field raises ValidationError.
    """
    model_config = ConfigDict(
        extra="forbid",
        frozen=True,  # immutable after creation
        str_strip_whitespace=True,
    )

    user_id: str = Field(..., min_length=1, max_length=64, pattern=r"^[a-zA-Z0-9_-]+$")
    status: SessionStatus
    expires_at: Optional[datetime] = None
    last_activity: Optional[datetime] = None
    roles: list[str] = Field(default_factory=list)

    @field_validator("roles")
    @classmethod
    def roles_must_be_lowercase(cls, v: list[str]) -> list[str]:
        return [role.lower().strip() for role in v if role.strip()]


class SessionResponse(BaseModel):
    """API response wrapper. Also sealed."""
    model_config = ConfigDict(extra="forbid", frozen=True)

    session: UserSession
    retrieved_at: datetime = Field(default_factory=datetime.utcnow)
