import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))

from database import Base, get_db
from app import app
from models import Creature

# In-memory SQLite for tests
SQLALCHEMY_DATABASE_URL = "sqlite://"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


SAMPLE = {
    "name": "Goblin",
    "size": "Small",
    "creature_type": "Humanoid",
    "armor_class": 15,
    "hit_points": 7,
    "speed": "30 ft.",
    "ability_scores": {"str": 8, "dex": 14, "con": 10, "int": 10, "wis": 8, "cha": 8},
    "resistances": None,
    "vulnerabilities": None,
    "immunities": None,
    "actions": "Scimitar. Melee Weapon Attack: +4 to hit, reach 5 ft., one target. Hit: 5 (1d6 + 2) slashing damage.",
    "photo": None,
}


def test_create_creature():
    response = client.post("/creatures/", json=SAMPLE)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Goblin"
    assert data["armor_class"] == 15
    assert data["ability_scores"]["dex"] == 14
    assert "id" in data
    assert data["id"] >= 1


def test_read_all_creatures():
    client.post("/creatures/", json=SAMPLE)
    client.post("/creatures/", json={**SAMPLE, "name": "Orc"})
    response = client.get("/creatures/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    names = {c["name"] for c in data}
    assert names == {"Goblin", "Orc"}


def test_read_one_creature():
    create = client.post("/creatures/", json=SAMPLE)
    creature_id = create.json()["id"]
    response = client.get(f"/creatures/{creature_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == creature_id
    assert data["name"] == "Goblin"
    assert data["hit_points"] == 7


def test_read_one_not_found():
    response = client.get("/creatures/9999")
    assert response.status_code == 404


def test_update_creature():
    create = client.post("/creatures/", json=SAMPLE)
    creature_id = create.json()["id"]
    update_payload = {
        "name": "Goblin Warchief",
        "hit_points": 20,
        "armor_class": 17,
    }
    response = client.put(f"/creatures/{creature_id}", json=update_payload)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Goblin Warchief"
    assert data["hit_points"] == 20
    assert data["armor_class"] == 17
    assert data["size"] == "Small" 


def test_delete_creature():
    create = client.post("/creatures/", json=SAMPLE)
    creature_id = create.json()["id"]
    response = client.delete(f"/creatures/{creature_id}")
    assert response.status_code == 204
    get_resp = client.get(f"/creatures/{creature_id}")
    assert get_resp.status_code == 404
