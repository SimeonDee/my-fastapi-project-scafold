# my-fastapi-project-scafold
A personal FastAPI project-scalfold as base structure for my FastAPI projects.

FastAPI production-ready scaffold with a single User resource, JWT auth,
SQLAlchemy (async) + PostgreSQL, Pydantic schemas and simple service layer.

Quickstart
1. Copy `.env.example` to `.env` and fill values
2. Create a PostgreSQL database and set DATABASE_URL in `.env`
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `./run.sh`

Endpoints
- POST /api/v1/auth/register - register new user
- POST /api/v1/auth/token - token (OAuth2 password flow)
- GET /api/v1/users/me - get current user (requires Bearer token)

Database migrations (Alembic)
1. Install dependencies: pip install -r requirements.txt
2. Set `DATABASE_URL` in `.env` to your DB
3. Initialize alembic (if not present): `alembic init alembic`
4. Edit `alembic/env.py` to import your models (this scaffold includes a basic env.py)
5. Create migration: `alembic revision --autogenerate -m "init"`
6. Apply migrations: `alembic upgrade head`

Run with Docker Compose (Postgres)
1. Start Postgres: `docker-compose up -d`
2. Set `DATABASE_URL` in `.env` to: `postgresql://postgres:postgres@localhost:5432/app_db`
3. Run the app: `uvicorn app.main:app --reload`

