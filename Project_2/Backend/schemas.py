from typing import Optional, Dict
from pydantic import BaseModel, Field


class CreatureBase(BaseModel):
    photo: Optional[str] = None
    name: str
    size: str
    creature_type: str
    armor_class: int = Field(..., ge=0)
    hit_points: int = Field(..., ge=1)
    speed: str
    ability_scores: Dict[str, int] # Holds all scores
    resistances: Optional[str] = None
    vulnerabilities: Optional[str] = None
    immunities: Optional[str] = None
    actions: str


class CreatureCreate(CreatureBase):
    pass


class CreatureUpdate(BaseModel):
    photo: Optional[str] = None
    name: Optional[str] = None
    size: Optional[str] = None
    creature_type: Optional[str] = None
    armor_class: Optional[int] = Field(None, ge=0)
    hit_points: Optional[int] = Field(None, ge=1)
    speed: Optional[str] = None
    ability_scores: Optional[Dict[str, int]] = None
    resistances: Optional[str] = None
    vulnerabilities: Optional[str] = None
    immunities: Optional[str] = None
    actions: Optional[str] = None


class Creature(CreatureBase):
    id: int
    class Config:
        from_attributes = True  # Pydantic v2; use orm_mode = True for v1
