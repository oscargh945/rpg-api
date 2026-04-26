from sqlalchemy import Column, Integer, String

from database import Base


class Character(Base):
    __tablename__ = "characters"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(80), unique=True, nullable=False)
    skin_color = Column(String(40), nullable=False)
    race = Column(String(40), nullable=False)
    strength = Column(Integer, nullable=False)
    agility = Column(Integer, nullable=False)
    magic = Column(Integer, nullable=False)
    knowledge = Column(Integer, nullable=False)
