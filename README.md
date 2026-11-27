# D&D Monsters App

Full-stack CRRUD app for Dungeons & Dragons monsters.

## Setup

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app:app --reload --port 8000