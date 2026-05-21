import uuid

from sqlalchemy import (
    String,
    Integer,
    DateTime,
    Boolean,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    username: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False,
    )

    password_hash: Mapped[str]

    phone_number: Mapped[str | None]

    totp_secret: Mapped[str | None]

    recovery_codes: Mapped[str | None]

    failed_attempts: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    lockout_until: Mapped[DateTime | None]

    is_2fa_enabled: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
    )