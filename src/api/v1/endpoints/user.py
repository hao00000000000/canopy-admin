from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from src.api.v1.schemas.user import UserCreate, UserRead, UserReadList
from src.db.session import get_session
from src.services import user as user_service

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/", response_model=UserReadList)
async def get_all_users(session: AsyncSession = Depends(get_session), limit: int = Query(default=10), offset: int = Query(default=0)):
    users = await user_service.get_all_users(session, limit=limit, offset=offset)
    count = await user_service.get_users_count(session)
    return UserReadList(
        users=[UserRead.model_validate(user) for user in users],
        limit=limit,
        offset=offset,
        total=count,
    )

@router.get("/{user_id}", response_model=UserRead)
async def get_user(user_id: UUID, session: AsyncSession = Depends(get_session)):
    if not (user := await user_service.get_user_or_none(session, user_id)):
        raise HTTPException(status_code=404, detail="User not found")
    return UserRead.model_validate(user)

@router.post("/", response_model=UserRead)
async def create_user(user: UserCreate, session: AsyncSession = Depends(get_session)):
    return await user_service.create_user(session, user.to_service_command())
