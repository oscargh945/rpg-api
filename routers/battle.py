from fastapi import APIRouter, Depends, HTTPException, Query

from database import get_db
from models import Character
from schemas import BattleIn
from services.battle_service import simulate

router = APIRouter(prefix="/battle", tags=["battle"])


@router.post("")
async def battle(data: BattleIn, seed: int | None = Query(default=None), db=Depends(get_db)):
    if data.character1_id == data.character2_id:
        raise HTTPException(status_code=422, detail="A character cannot fight itself")

    c1 = await db.get(Character, data.character1_id)
    c2 = await db.get(Character, data.character2_id)

    if not c1 or not c2:
        raise HTTPException(status_code=404, detail="Character not found")

    return simulate(c1, c2, seed=seed)
