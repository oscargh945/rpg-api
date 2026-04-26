from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from database import get_db
from models import Character
from schemas import CharacterIn, CharacterOut

router = APIRouter(prefix="/characters", tags=["characters"])


@router.post("", response_model=CharacterOut, status_code=201)
async def create_character(data: CharacterIn, db=Depends(get_db)):
    character = Character(**data.model_dump())
    db.add(character)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=422, detail="Character name already exists")
    await db.refresh(character)
    return character


@router.get("", response_model=list[CharacterOut])
async def list_characters(db=Depends(get_db)):
    result = await db.execute(select(Character).order_by(Character.id))
    return result.scalars().all()


@router.get("/{character_id}", response_model=CharacterOut)
async def get_character(character_id: int, db=Depends(get_db)):
    character = await db.get(Character, character_id)
    if not character:
        raise HTTPException(status_code=404, detail="Character not found")
    return character


@router.put("/{character_id}", response_model=CharacterOut)
async def update_character(character_id: int, data: CharacterIn, db=Depends(get_db)):
    character = await db.get(Character, character_id)
    if not character:
        raise HTTPException(status_code=404, detail="Character not found")
    for field, value in data.model_dump().items():
        setattr(character, field, value)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=422, detail="Character name already exists")
    await db.refresh(character)
    return character


@router.delete("/{character_id}", status_code=204)
async def delete_character(character_id: int, db=Depends(get_db)):
    character = await db.get(Character, character_id)
    if not character:
        raise HTTPException(status_code=404, detail="Character not found")
    await db.delete(character)
    await db.commit()
