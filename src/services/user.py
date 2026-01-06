from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from src.db.models import User
from src.db.operations import (add_and_commit, select_all, select_count,
                               select_one_or_none)
from src.services.commands.user import CreateUserCommand
from src.tools.security import hash_password


async def create_user(session: AsyncSession, create_cmd: CreateUserCommand) -> User:
    if user := await select_one_or_none(session, User, User.email == create_cmd.email):
        return user
    password_hash = hash_password(create_cmd.password)
    user = User(
        email=create_cmd.email,
        username=create_cmd.username,
        password_hash=password_hash,
    )
    return await add_and_commit(session, user)

async def get_all_users(session: AsyncSession, limit: int = 0, offset: int = 0) -> list[User]:
    return await select_all(session, User, limit, offset)

async def get_users_count(session: AsyncSession) -> int:
    return await select_count(session, User)

async def get_user_or_none(session: AsyncSession, user_id: UUID) -> User | None:
    return await select_one_or_none(session, User, User.id == user_id)
