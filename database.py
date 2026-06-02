from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from typing import Annotated
from fastapi import Depends


DATABASE_URL = "sqlite+aiosqlite:///library.db"
async_engine = create_async_engine(DATABASE_URL, echo=True)
AsyncSessionLocal = async_sessionmaker(bind=async_engine)


class Base(DeclarativeBase):
    pass



async def get_db():
   async with AsyncSessionLocal() as db:
        yield db



SessionDep = Annotated[AsyncSession, Depends(get_db)]