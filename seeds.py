from sqlalchemy import select

from models import Character

DEFAULT_CHARACTERS = [
    {"name": "Thorin", "skin_color": "fair", "race": "Warrior",
     "strength": 90, "agility": 40, "magic": 10, "knowledge": 50},
    {"name": "Elaria", "skin_color": "pale", "race": "Mage",
     "strength": 25, "agility": 55, "magic": 95, "knowledge": 85},
    {"name": "Kael", "skin_color": "olive", "race": "Rogue",
     "strength": 50, "agility": 95, "magic": 30, "knowledge": 60},
    {"name": "Brunhild", "skin_color": "tan", "race": "Paladin",
     "strength": 80, "agility": 50, "magic": 60, "knowledge": 70},
    {"name": "Faelar", "skin_color": "green", "race": "Druid",
     "strength": 55, "agility": 65, "magic": 75, "knowledge": 80},
]


async def seed(session):
    result = await session.execute(select(Character))
    if result.scalars().first():
        return
    for data in DEFAULT_CHARACTERS:
        session.add(Character(**data))
    await session.commit()
