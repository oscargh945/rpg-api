from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import Base, SessionLocal, engine
from routers import battle, characters
from seeds import seed


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    async with SessionLocal() as session:
        await seed(session)
    yield


app = FastAPI(title="RPG API", lifespan=lifespan)

app.include_router(characters.router)
app.include_router(battle.router)


@app.get("/")
async def root():
    return {"message": "RPG API - go to /docs"}
