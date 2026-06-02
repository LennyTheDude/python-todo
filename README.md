# Full-Stack Todo App

React + Vite + TypeScript frontend and FastAPI + PostgreSQL backend with JWT authentication.

## Project structure

```
/
├── client/     # React frontend
└── server/     # FastAPI backend
```

## Prerequisites

- Node.js 20+
- Python 3.12
- PostgreSQL

## Local development

### Database

Create a PostgreSQL database, then configure the server:

```bash
cd server
cp .env.example .env
# Edit DATABASE_URL and JWT_SECRET
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload --port 8000
```

### Backend environment

| Variable       | Example                                              |
|----------------|------------------------------------------------------|
| `DATABASE_URL` | `postgresql+asyncpg://user:pass@localhost:5432/todos` |
| `JWT_SECRET`   | long random string                                   |
| `FRONTEND_URL` | `http://localhost:5173`                              |

### Frontend

```bash
cd client
cp .env.example .env
npm install
npm run dev
```

| Variable         | Example                      |
|------------------|------------------------------|
| `VITE_API_URL`   | `http://localhost:8000/api`  |

Open http://localhost:5173. The Vite dev server proxies `/api` to the backend when `VITE_API_URL` is unset.

## API endpoints

| Method | Path                 | Auth     |
|--------|----------------------|----------|
| GET    | `/api/health`        | No       |
| POST   | `/api/auth/register` | No       |
| POST   | `/api/auth/login`    | No       |
| GET    | `/api/todos`         | Bearer   |
| POST   | `/api/todos`         | Bearer   |
| PATCH  | `/api/todos/{id}`    | Bearer   |
| DELETE | `/api/todos/{id}`    | Bearer   |

## Deploy to Vercel

Deploy **two separate Vercel projects** (or a monorepo with two root directories).

### Backend (`server/`)

1. Create a Vercel project with **Root Directory** = `server`.
2. Add environment variables:
   - `DATABASE_URL` — use a hosted PostgreSQL URL with the `postgresql+asyncpg://` scheme (e.g. Neon, Supabase, Railway).
   - `JWT_SECRET`
   - `FRONTEND_URL` — your deployed frontend URL (e.g. `https://your-app.vercel.app`)
3. Run migrations against production before or after first deploy:
   ```bash
   alembic upgrade head
   ```
4. Deploy. `vercel.json` routes all traffic to `main.py` via `@vercel/python`.

API base URL will be `https://<your-api>.vercel.app/api`.

### Frontend (`client/`)

1. Create a Vercel project with **Root Directory** = `client`.
2. Set environment variable:
   - `VITE_API_URL` = `https://<your-api>.vercel.app/api`
3. Deploy. `vercel.json` rewrites SPA routes to `index.html`.

### CORS

Set `FRONTEND_URL` on the API to the exact frontend origin (no trailing slash).

## Tech stack

- **Frontend:** React, Vite, TypeScript, React Router, Axios
- **Backend:** FastAPI, SQLAlchemy 2.0 (async), Alembic, JWT, passlib/bcrypt
- **Database:** PostgreSQL
