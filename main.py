from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import async_engine, Base
from routers.books import router
from models.books import Book




@asynccontextmanager
async def lifespan(app: FastAPI):
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield



app = FastAPI(lifespan=lifespan)

app.include_router(router)
