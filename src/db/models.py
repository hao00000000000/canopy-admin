from datetime import datetime, timezone

from sqlalchemy import DateTime, ForeignKey, String, text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass

class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=text("CURRENT_TIMESTAMP"),
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=text("CURRENT_TIMESTAMP"),
        onupdate=text("CURRENT_TIMESTAMP"),
        nullable=False,
    )

class IdMixin:
    id: Mapped[str] = mapped_column(
        UUID(as_uuid=False),
        primary_key=True,
        server_default=text("gen_random_uuid()"),
    )

class FilterType(Base, IdMixin, TimestampMixin):
    __tablename__ = "filter_types"

    name: Mapped[str] = mapped_column(String)
    schema: Mapped[dict] = mapped_column(JSONB, nullable=False)

class Filter(Base, IdMixin, TimestampMixin):
    __tablename__ = "filters"

    title: Mapped[str] = mapped_column(String)
    definition: Mapped[dict] = mapped_column(JSONB, nullable=False)

class User(Base, IdMixin, TimestampMixin):
    __tablename__ = "users"

    username: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String, unique=True)
    password_hash: Mapped[str] = mapped_column(String)

class UserFilter(Base, IdMixin):
    __tablename__ = "user_filters"

    filter_id: Mapped[str] = mapped_column(ForeignKey("filters.id"))
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"))

    user: Mapped["User"] = relationship()
    filter: Mapped["Filter"] = relationship()


