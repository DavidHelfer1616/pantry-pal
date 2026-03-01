# Pantry Pal

Full-stack recipe/pantry tracker. FastAPI backend + React/Vite frontend.

## Stack

- **Backend:** Python/FastAPI, SQLAlchemy, SQLite (`backend/pantry.db`)
- **Frontend:** React 18, React Router, Vite (no UI library)

## Starting the app

Always kill stale processes first, then start both servers:

```bash
# Kill any leftover processes (use PowerShell — more reliable on Windows)
powershell -Command "Get-Process python,node -ErrorAction SilentlyContinue | Stop-Process -Force"

# Backend (port 8000)
cd backend && source venv/Scripts/activate && uvicorn app.main:app --reload --port 8000 &

# Frontend (port 5173)
cd frontend && npm run dev &
```

## Stopping the app

```bash
powershell -Command "Get-Process python,node -ErrorAction SilentlyContinue | Stop-Process -Force"
```

## Seeding the database

Requires the backend to be running first.

```bash
cd backend && source venv/Scripts/activate && python seed.py
```

Seed script clears all existing data and repopulates with 5 recipes + 18 pantry items.

## Key files

| File | Purpose |
|------|---------|
| `backend/app/main.py` | FastAPI app entry point, CORS config |
| `backend/app/models.py` | SQLAlchemy models (Recipe, PantryItem, etc.) |
| `backend/app/schemas.py` | Pydantic request/response schemas |
| `backend/app/units.py` | Unit conversion logic for pantry comparisons |
| `backend/app/routers/recipes.py` | Recipe CRUD + can_make logic |
| `backend/app/routers/pantry.py` | Pantry CRUD |
| `backend/app/routers/shopping.py` | Shopping list |
| `backend/seed.py` | Dev seed script |
| `frontend/src/App.jsx` | Root component + routing |

## CORS

Backend allows `http://localhost:5173` only. If Vite picks a different port (e.g. 5174, 5175 due to stale processes), update `backend/app/main.py` or kill stale node processes and restart.

## Unit conversion

`backend/app/units.py` handles weight (g, kg, lb, oz) and volume (ml, l, tsp, tbsp, cups) conversions so the pantry checker correctly compares e.g. 1 kg vs 500 g.
