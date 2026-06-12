from contextlib import asynccontextmanager
import asyncio
from fastapi import FastAPI
import models
from db import engine, AsyncSessionLocal
from services.cbr import fetch_rates

from routers import currencies
from routers import users
from routers import subscriptions

app = FastAPI()

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(lambda conn: models.Currency.__table__.drop(conn, checkfirst=True))
        await conn.run_sync(models.Base.metadata.create_all)
        
    async with AsyncSessionLocal() as db:
        currencies = await asyncio.to_thread(fetch_rates)
        db.add_all(map(
            lambda c: models.Currency(code=c["CharCode"], name=c["Name"]),
            currencies
        ))
        await db.commit()

app.include_router(currencies.router, prefix="/currencies")
app.include_router(users.router, prefix="/users")
app.include_router(subscriptions.router, prefix="/subscriptions")

