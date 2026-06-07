import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_read_organizations_unauthorized(async_client: AsyncClient):
    response = await async_client.get("/api/v1/organizations/")
    assert response.status_code == 401
    assert response.json() == {"detail": "Not authenticated"}

# We would add tests with an authenticated user here, but that requires
# creating a user in the test db, generating a token, and passing it
# in the Authorization header. For MVP phase 1, we ensure the routes exist and are protected.
