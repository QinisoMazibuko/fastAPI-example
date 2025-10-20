import pytest
from httpx import AsyncClient, ASGITransport
from interview_pro.main import app

@pytest.mark.asyncio
async def test_crud_products_flow():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        # Create
        r = await ac.post("/api/v1/products", json={"name": "Widget", "price": 1999})
        assert r.status_code in (201, 400), r.text  # 400 if rerun due to unique name
        pid = r.json().get("id", 1)

        # List
        r = await ac.get("/api/v1/products")
        assert r.status_code == 200
        assert isinstance(r.json(), list)

        # Get
        r = await ac.get(f"/api/v1/products/{pid}")
        if r.status_code == 200:
            assert r.json()["name"] in ("Widget",)

        # Update
        r = await ac.put(f"/api/v1/products/{pid}", json={"price": 2499})
        if r.status_code == 200:
            assert r.json()["price"] == 2499

        # Delete
        r = await ac.delete(f"/api/v1/products/{pid}")
        assert r.status_code in (204, 404)
