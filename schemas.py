from pydantic import BaseModel, Field


class CharacterIn(BaseModel):
    name: str
    skin_color: str
    race: str
    strength: int = Field(ge=1, le=100)
    agility: int = Field(ge=1, le=100)
    magic: int = Field(ge=1, le=100)
    knowledge: int = Field(ge=1, le=100)


class CharacterOut(CharacterIn):
    id: int

    class Config:
        from_attributes = True


class BattleIn(BaseModel):
    character1_id: int = Field(gt=0)
    character2_id: int = Field(gt=0)
