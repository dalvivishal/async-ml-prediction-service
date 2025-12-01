import pytest
from httpx import AsyncClient, ASGITransport
from main import app


@pytest.mark.asyncio
async def test_predict_endpoint():
    transport = ASGITransport(app=app)
    async with app.router.lifespan_context(app):
        async with AsyncClient(
            transport=transport, base_url="http://localhost:8000"
        ) as ac:
            payload = {"sqft": 2500, "bedrooms": 3, "location": "Urban"}

            response = await ac.post("/predict", json=payload)

            if response.status_code != 200:
                print("DEBUG Response:", response.json())

            assert response.status_code == 200
            assert "predicted_price" in response.json()
            assert isinstance(response.json()["predicted_price"], float)
