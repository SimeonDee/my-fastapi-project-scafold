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
