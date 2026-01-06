from typing import TypeVar, overload

from sqlalchemy import Select, func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import ColumnElement

from src.db.models import Base

ModelType = TypeVar("ModelType", bound=Base)


async def add_and_commit(session: AsyncSession, model: ModelType) -> ModelType:
    session.add(model)
    await session.commit()
    await session.refresh(model)
    return model


@overload
async def select_one_or_none(
    session: AsyncSession, query: Select[tuple[ModelType]]
) -> ModelType | None:
    ...


@overload
async def select_one_or_none(
    session: AsyncSession, model: type[ModelType], *where_clauses: ColumnElement[bool]
) -> ModelType | None:
    ...


async def select_one_or_none(
    session: AsyncSession,
    model_or_query: type[ModelType] | Select[tuple[ModelType]],
    *where_clauses: ColumnElement[bool],
) -> ModelType | None:
    if isinstance(model_or_query, Select):
        query = model_or_query
    else:
        query = select(model_or_query)
        if where_clauses:
            query = query.where(*where_clauses)

    result = await session.execute(query)
    return result.scalar_one_or_none()


async def select_all(session: AsyncSession, model: type[ModelType], limit: int = 0, offset: int = 0) -> list[ModelType]:
    query = select(model)
    if limit:
        query = query.limit(limit)
    if offset:
        query = query.offset(offset)
    result = await session.execute(query)
    return result.scalars().all()

@overload
async def select_count(
    session: AsyncSession, query: Select[tuple[int]]
) -> int:
    ...


@overload
async def select_count(
    session: AsyncSession, model: type[ModelType], *where_clauses: ColumnElement[bool]
) -> int:
    ...


async def select_count(
    session: AsyncSession,
    model_or_query: type[ModelType] | Select[tuple[int]],
    *where_clauses: ColumnElement[bool],
) -> int:
    """
    Возвращает количество элементов в таблице.

    Использование:
        1. С готовым query объектом:
           query = select(func.count()).select_from(User).where(User.active == True)
           count = await select_count(session, query)

        2. С моделью и условиями:
           count = await select_count(session, User)
           count = await select_count(session, User, User.active == True)
    """
    if isinstance(model_or_query, Select):
        query = model_or_query
    else:
        query = select(func.count()).select_from(model_or_query)
        if where_clauses:
            query = query.where(*where_clauses)

    result = await session.execute(query)
    return result.scalar_one()
