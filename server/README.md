# Todo API (FastAPI)

## Setup

```bash
cd server
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set `DATABASE_URL` to your PostgreSQL connection string (async driver):
```
postgresql+asyncpg://user:password@host:5432/dbname
```

If you see `password authentication failed for user "postgres"`, the password in `.env`'s `DATABASE_URL` does not match your local Postgres user.

Run migrations:

```bash
alembic upgrade head
```

Start locally:

```bash
uvicorn app.main:app --reload --port 8000
```

## Environment variables

| Variable       | Description                          |
|----------------|--------------------------------------|
| `DATABASE_URL` | Async SQLAlchemy URL (`+asyncpg`)    |
| `JWT_SECRET`   | Secret for signing JWT access tokens |
| `FRONTEND_URL` | CORS origin for the React app        |

## API

- `GET /api/health`
- `POST /api/auth/register`
- `POST /api/auth/login`
- `GET /api/todos` (Bearer token)
- `POST /api/todos` (Bearer token)
- `PATCH /api/todos/{id}` (Bearer token)
- `DELETE /api/todos/{id}` (Bearer token)
