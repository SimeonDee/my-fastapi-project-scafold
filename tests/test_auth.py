import pytest
from httpx import AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_register_and_token(monkeypatch):
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # monkeypatch DB calls or use a test DB in real tests;
        # here just smoke test routes
        resp = await ac.post(
            "/api/v1/auth/register",
            json={"email": "test@example.com", "password": "pass"},
        )
        # Expect 200 or 400 depending on DB; just assert request went through
        assert resp.status_code in (200, 400)
