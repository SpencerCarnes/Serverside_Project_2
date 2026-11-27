from sqlalchemy import Column, Integer, String, Text, JSON
from database import Base


class Creature(Base):
    __tablename__ = "creatures"

    id = Column(Integer, primary_key=True, index=True)
    photo = Column(String, nullable=True) # Optional photo
    name = Column(String, nullable=False, index=True)
    size = Column(String, nullable=False) # Meant for standard sizes (tiny, small, medium, etc.)
    creature_type = Column(String, nullable=False)
    armor_class = Column(Integer, nullable=False)
    hit_points = Column(Integer, nullable=False)
    speed = Column(String, nullable=False) # Theoretically would be "30 ft., fly 60 ft."
    ability_scores = Column(JSON, nullable=False) # This holds the ability scores in a dictionary in order
    resistances = Column(Text, nullable=True) # Optional because obviously
    vulnerabilities = Column(Text, nullable=True) # Optional because obviously
    immunities = Column(Text, nullable=True) # Optional because obviously
    actions = Column(Text, nullable=False)
