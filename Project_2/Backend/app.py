from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import engine, get_db, Base
from schemas import Creature, CreatureCreate, CreatureUpdate
from models import Creature as CreatureModel

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="D&D Monsters API",
    description="API for managing Dungeons & Dragons monsters",
    version="1.0.0",
)


@app.post("/creatures/", response_model=Creature, status_code=status.HTTP_201_CREATED)
def create_creature(creature: CreatureCreate, db: Session = Depends(get_db)):
    db_creature = CreatureModel(**creature.model_dump())
    db.add(db_creature)
    db.commit()
    db.refresh(db_creature)
    return db_creature


@app.get("/creatures/", response_model=List[Creature])
def read_creatures(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    creatures = db.query(CreatureModel).offset(skip).limit(limit).all()
    return creatures


@app.get("/creatures/{creature_id}", response_model=Creature)
def read_creature(creature_id: int, db: Session = Depends(get_db)):
    creature = db.query(CreatureModel).filter(CreatureModel.id == creature_id).first()
    if creature is None:
        raise HTTPException(status_code=404, detail="Monster not found")
    return creature


@app.put("/creatures/{creature_id}", response_model=Creature)
def update_creature(
    creature_id: int, creature_update: CreatureUpdate, db: Session = Depends(get_db)
):
    db_creature = db.query(CreatureModel).filter(CreatureModel.id == creature_id).first()
    if db_creature is None:
        raise HTTPException(status_code=404, detail="Creature not found")

    update_data = creature_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_creature, key, value)

    db.commit()
    db.refresh(db_creature)
    return db_creature


@app.delete("/creatures/{creature_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_creature(creature_id: int, db: Session = Depends(get_db)):
    db_creature = db.query(CreatureModel).filter(CreatureModel.id == creature_id).first()
    if db_creature is None:
        raise HTTPException(status_code=404, detail="Monster not found")
    db.delete(db_creature)
    db.commit()
    return None
