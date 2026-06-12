import asyncio

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from db import get_db, engine
import models
from services import cbr

router = APIRouter()

@router.get("/")
async def get_currencies(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(models.Currency))
    return result.scalars().all()

@router.post("/update")
async def update_currencies(db: AsyncSession = Depends(get_db)):
    data = await asyncio.to_thread(cbr.fetch_rates)
    
    async with engine.begin() as conn:
        await conn.run_sync(models.Currency.__table__.drop)
        await conn.run_sync(models.Currency.__table__.create)
    
    db.add_all(map(
        lambda c: models.Currency(code=c["CharCode"], name=c["Name"]),
        data
    ))

    await db.commit()

    return {"status": "updated"}
