from datetime import datetime
from sqlalchemy import String, JSON, DateTime, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.orm import relationship

class Base(DeclarativeBase):
    pass

class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(DateTime)
    updated_at: Mapped[datetime] = mapped_column(DateTime)

class IdMixin:
    id: Mapped[int] = mapped_column(primary_key=True)

class NameMixin:
    name: Mapped[str] = mapped_column(String)

class FilterType(Base, IdMixin, NameMixin, TimestampMixin):
    __tablename__ = "filter_types"

    schema: Mapped[dict] = mapped_column(JSON)

class Filter(Base, IdMixin, NameMixin, TimestampMixin):
    __tablename__ = "filters"

    definition: Mapped[dict] = mapped_column(JSON)

class User(Base, IdMixin, TimestampMixin):
    __tablename__ = "users"

    email: Mapped[str] = mapped_column(String, unique=True)
    password_hash: Mapped[str] = mapped_column(String)

class UserFilter(Base, IdMixin):
    __tablename__ = "user_filters"

    filter_id: Mapped[int] = mapped_column(ForeignKey("filters.id"))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    user: Mapped["User"] = relationship()
    filter: Mapped["Filter"] = relationship()


