import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_read_users_unauthorized(async_client: AsyncClient):
    response = await async_client.get("/api/v1/users/")
    assert response.status_code == 401
    assert response.json() == {"detail": "Not authenticated"}

@pytest.mark.asyncio
async def test_create_user_unauthorized(async_client: AsyncClient):
    response = await async_client.post("/api/v1/users/", json={
        "email": "test@example.com",
        "password": "password123",
        "full_name": "Test User",
        "role": "field_officer"
    })
    assert response.status_code == 401
    assert response.json() == {"detail": "Not authenticated"}
