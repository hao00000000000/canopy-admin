from pydantic import BaseModel, ConfigDict, EmailStr, Field

from src.api.v1.schemas.mixins import IdMixin, PaginationMixin, TimestampMixin
from src.services.commands.user import CreateUserCommand


class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

    def to_service_command(self) -> CreateUserCommand:
        return CreateUserCommand(
            username=self.username,
            email=str(self.email),
            password=self.password,
        )

class UserRead(IdMixin, TimestampMixin):
    model_config = ConfigDict(from_attributes=True)

    username: str
    email: EmailStr

class UserReadList(PaginationMixin):
    users: list[UserRead]
