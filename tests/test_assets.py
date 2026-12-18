
def test_create_asset(client, portfolio_id):
    payload = {
        "portfolio_id": portfolio_id,
        "asset_name": "Test Office Building",
        "asset_type": "Commercial",
        "city": "Pune",
        "asset_value": "2500000.00"
    }

    response = client.post("/api/assets/", json=payload)

    assert response.status_code == 201

    data = response.get_json()

    assert data["asset_name"] == "Test Office Building"
    assert data["city"] == "Pune"
    assert data["asset_type"] == "Commercial"
    assert data["portfolio_id"] == portfolio_id


def test_create_asset_with_negative_value(client, portfolio_id):
    payload = {
        "portfolio_id": portfolio_id,
        "asset_name": "Invalid Asset",
        "asset_type": "Commercial",
        "city": "Pune",
        "asset_value": "-5000.00"
    }

    response = client.post("/api/assets/", json=payload)

    assert response.status_code == 422

    data = response.get_json()
    assert data["error"]["status"] == 422


def test_create_asset_with_missing_field(client, portfolio_id):
    payload = {
        "portfolio_id": portfolio_id,
        "asset_name": "Incomplete Asset",
        "asset_type": "Commercial",
        "city": "Pune"
    }

    response = client.post("/api/assets/", json=payload)

    assert response.status_code == 422


def test_get_all_assets(client, portfolio_id):
    payload = {
        "portfolio_id": portfolio_id,
        "asset_name": "Asset For Listing",
        "asset_type": "Residential",
        "city": "Mumbai",
        "asset_value": "1500000.00"
    }

    create_response = client.post("/api/assets/", json=payload)
    assert create_response.status_code == 201

    response = client.get("/api/assets/")

    assert response.status_code == 200

    data = response.get_json()
    assert isinstance(data, list)
    assert len(data) >= 1
    assert any(
        asset["asset_name"] == "Asset For Listing"
        for asset in data
    )


def test_get_asset_by_id(client, portfolio_id):
    payload = {
        "portfolio_id": portfolio_id,
        "asset_name": "Asset For Retrieval",
        "asset_type": "Commercial",
        "city": "Pune",
        "asset_value": "2000000.00"
    }

    create_response = client.post("/api/assets/", json=payload)
    assert create_response.status_code == 201

    asset_id = create_response.get_json()["asset_id"]

    response = client.get(f"/api/assets/{asset_id}")

    assert response.status_code == 200

    data = response.get_json()
    assert data["asset_id"] == asset_id
    assert data["asset_name"] == "Asset For Retrieval"


def test_get_asset_not_found(client):
    response = client.get("/api/assets/999999")

    assert response.status_code == 404

    data = response.get_json()
    assert data["error"]["status"] == 404


def test_update_asset(client, portfolio_id):
    payload = {
        "portfolio_id": portfolio_id,
        "asset_name": "Asset Before Update",
        "asset_type": "Commercial",
        "city": "Pune",
        "asset_value": "1000000.00"
    }

    create_response = client.post("/api/assets/", json=payload)
    assert create_response.status_code == 201

    asset_id = create_response.get_json()["asset_id"]

    update_payload = {
        "portfolio_id": portfolio_id,
        "asset_name": "Asset After Update",
        "asset_type": "Residential",
        "city": "Mumbai",
        "asset_value": "1800000.00"
    }

    response = client.put(
        f"/api/assets/{asset_id}",
        json=update_payload
    )

    assert response.status_code == 200

    data = response.get_json()
    assert data["asset_name"] == "Asset After Update"


def test_delete_asset(client, portfolio_id):
    payload = {
        "portfolio_id": portfolio_id,
        "asset_name": "Asset To Delete",
        "asset_type": "Commercial",
        "city": "Pune",
        "asset_value": "1500000.00"
    }

    create_response = client.post("/api/assets/", json=payload)
    assert create_response.status_code == 201

    asset_id = create_response.get_json()["asset_id"]

    response = client.delete(f"/api/assets/{asset_id}")

    assert response.status_code == 204

    get_response = client.get(f"/api/assets/{asset_id}")
    assert get_response.status_code == 404


def test_delete_asset_not_found(client):
    response = client.delete("/api/assets/999999")

    assert response.status_code == 404


def test_request_id_header(client):
    response = client.get("/api/assets/")

    assert response.headers.get("X-Request-ID") is not None
    assert len(response.headers["X-Request-ID"]) > 0

def test_create_asset_with_invalid_portfolio(client):
    payload = {
        "portfolio_id": 999999,
        "asset_name": "Test Building",
        "asset_type": "Commercial",
        "city": "Pune",
        "asset_value": 500000
    }

    response = client.post("/api/assets/", json=payload)

    assert response.status_code == 404
    assert response.json["error"]["message"] == "Portfolio not found"

def test_create_duplicate_asset_in_same_portfolio(client, portfolio_id):
    payload = {
        "portfolio_id": portfolio_id,
        "asset_name": "Office Building",
        "asset_type": "Commercial",
        "city": "Pune",
        "asset_value": 500000
    }

    first_response = client.post("/api/assets/", json=payload)
    second_response = client.post("/api/assets/", json=payload)

    assert first_response.status_code == 201
    assert second_response.status_code == 409