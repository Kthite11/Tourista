# Tourista Multi-Agent Bootstrap

Tourista is scaffolded by three agents orchestrated by `agents/master_agent.py`:
- Backend agent: FastAPI API scaffold
- Frontend agent: Vite + React + TypeScript UI scaffold
- Deployment agent: Docker and CI scaffolds

## 1) Regenerate Project Artifacts

From repository root:

```powershell
c:/Users/V-Komal.Thite/Desktop/Tourista/.venv/Scripts/python.exe agents/master_agent.py
```

This regenerates backend, frontend, and deployment files.

## 2) Run Backend Locally

```powershell
cd backend
c:/Users/V-Komal.Thite/Desktop/Tourista/.venv/Scripts/python.exe -m pip install -r requirements.txt
c:/Users/V-Komal.Thite/Desktop/Tourista/.venv/Scripts/python.exe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Health check: `http://localhost:8000/health`

Auth login endpoint (dev seed users):
- `POST http://localhost:8000/auth/login`

Packages endpoint:
- `GET http://localhost:8000/packages?city=Pune`

## 3) Run Frontend Locally

```powershell
cd frontend
npm install
npm run dev
```

UI: `http://localhost:3000`

Main routes:
- `http://localhost:3000/tourist`
- `http://localhost:3000/company`
- `http://localhost:3000/admin`

## 4) Run Full Stack with Docker

```powershell
docker compose -f deployment/docker-compose.yml up --build
```

Services:
- Frontend: `http://localhost:3000`
- Backend: `http://localhost:8000`
- Postgres: `localhost:5432`
- Redis: `localhost:6379`

## 5) Optional PR Creation by Agents

Agent scripts can optionally create PRs if GitHub CLI is available.

```powershell
$env:TOURISTA_CREATE_PR="1"
```

If `gh` is not installed or auth is missing, scripts skip PR creation gracefully.

## Notes

- Backend scaffold now includes modular files under `backend/app/`:
	- `main.py`, `config.py`, `db.py`, `models.py`, `schemas.py`, `security.py`, and `routers/`
- Database layer is SQLAlchemy-ready and configured for PostgreSQL via `DATABASE_URL`.
- Frontend scaffold now includes routed pages and API stubs under `frontend/src/pages/` and `frontend/src/lib/api.ts`.
### working on learning github
### working on learning github