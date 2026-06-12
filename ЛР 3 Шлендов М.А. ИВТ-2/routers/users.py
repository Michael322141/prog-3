from fastapi import APIRouter, Depends, HTTPException  
from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import NoResultFound, IntegrityError
import models
import schemas
from db import get_db

router = APIRouter()

@router.get("/")
async def user_list(session: AsyncSession = Depends(get_db)):
    result = await session.execute(select(models.User))
    return result.scalars().all()

@router.post("/")
async def create_user(user: schemas.UserCreate, db: AsyncSession = Depends(get_db)):
    user = models.User(username=user.username, email=user.email)
    db.add(user)
    try:
        await db.commit()
    except:
        await db.rollback()
        raise HTTPException(status_code=409, detail="User already exists")

    await db.refresh(user)
    return user

@router.get("/{user_id}")
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(models.User).where(models.User.id == user_id)
    )
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(404, "User not found")

    return user

@router.put("/{user_id}")
async def update_user(user_id: int, schema: schemas.UserUpdate, db: AsyncSession = Depends(get_db)):
    user = await get_user(user_id, db)
    
    if schema.email is not None:
        user.email = schema.email

    user.username = schema.username

    try:
        await db.commit()
    except:
        await db.rollback()
        raise HTTPException(status_code=409, detail="Email already exists")

    await db.refresh(user)
    return user
        

@router.delete("/{user_id}")
async def delete_user(user_id: int, db: AsyncSession = Depends(get_db)):
    user = await get_user(user_id, db)
    await db.delete(user)
    await db.commit()
