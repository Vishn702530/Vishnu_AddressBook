from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Address Book API Running"
    }


def test_create_address():
    payload = {
        "name": "Vishnu",
        "street": "MG Road",
        "city": "Kochi",
        "state": "Kerala",
        "country": "India",
        "postal_code": "682001",
        "latitude": 9.9312,
        "longitude": 76.2673
    }

    response = client.post(
        "/addresses/",
        json=payload
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Vishnu"
    assert data["city"] == "Kochi"


def test_get_all_addresses():
    response = client.get("/addresses/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_invalid_latitude():
    payload = {
        "name": "Invalid User",
        "street": "Test Street",
        "city": "Test City",
        "state": "Test State",
        "country": "India",
        "postal_code": "123456",
        "latitude": 999,
        "longitude": 76.2673
    }

    response = client.post(
        "/addresses/",
        json=payload
    )

    assert response.status_code == 422


def test_nearby_addresses():
    response = client.get(
        "/addresses/nearby",
        params={
            "latitude": 9.9312,
            "longitude": 76.2673,
            "distance_km": 100
        }
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)