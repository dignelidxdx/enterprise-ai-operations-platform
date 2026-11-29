from fastapi.testclient import TestClient

from enterprise_ai.bootstrap.app import app


client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_replenishment_endpoint_returns_human_approval_requirement():
    response = client.post(
        "/api/v1/inventory/replenishment/recommendation",
        json={
            "product_id": "product-a",
            "stock_on_hand": 100,
            "daily_demand": 10,
            "lead_time_days": 14,
            "safety_stock_days": 7,
            "unit_cost": "50",
            "pending_purchase": 0,
        },
    )

    assert response.status_code == 200
    assert response.json()["recommended_quantity"] == 110
    assert response.json()["estimated_cost"] == "5500"
    assert response.json()["approval"]["required"] is True
    assert response.json()["approval"]["role"] == "manager"
