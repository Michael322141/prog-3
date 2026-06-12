from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
import models
import schemas
from db import get_db

router = APIRouter()

@router.post("/")
async def subscribe(schema: schemas.Subscription, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(models.Currency).where(models.Currency.id == schema.currency_id)
    )
    currency = result.scalar_one_or_none()

    if currency is None:
        raise HTTPException(404, "Курс не найдене")
    
    try:
        db.add(models.Subscription(user_id=schema.user_id, currency_id=schema.currency_id))
        await db.commit()
    except IntegrityError:
        raise HTTPException(409, "Уже подписан")
    
    return {"status": "subscribed"}


@router.delete("/")
async def unsubscribe(schema: schemas.Subscription, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(models.Subscription).where(models.Subscription.currency_id == schema.currency_id)
    )
    currency = result.scalar_one_or_none()

    if currency is None:
        raise HTTPException(404, "Подписка не найдена")

    db.delete(currency)
    await db.commit()
    
    return {"status": "unsubscribed"}

