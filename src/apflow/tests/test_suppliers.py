def test_create_supplier_returns_201(client):
    response = client.post(
        "/suppliers", json={"name": "Menigo Foodservice", "vat_number": "SE556012345601"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["id"] > 0
    assert data["name"] == "Menigo Foodservice"

def test_duplicate_vat_number_returns_409(client):
    body = {"name": "Menigo", "vat_number": "SE556012345601"}
    assert client.post("/suppliers", json=body).status_code == 201
    assert client.post("/suppliers", json=body).status_code == 409

def test_invalid_vat_number_returns_422(client):
    response = client.post("/suppliers", json={"name": "Bad", "vat_number": "12345"})
    assert response.status_code == 422

def test_get_missing_supplier_returns_404(client):
    assert client.get("/suppliers/999999").status_code == 404


def test_patch_changes_only_fields_sent(client):
    created = client.post(
        "/suppliers",
        json={"name": "Menigo", "vat_number": "SE556012345601", "email": "old@example.com"},
    )
    supplier_id = created.json()["id"]

    response = client.patch(f"/suppliers/{supplier_id}", json={"bank_account": "SE4550000000"})

    assert response.status_code == 200
    data = response.json()
    assert data["bank_account"] == "SE4550000000"
    assert data["email"] == "old@example.com"  # not sent, so must stay unchanged


def test_delete_then_get_returns_404(client):
    created = client.post("/suppliers", json={"name": "Menigo", "vat_number": "SE556012345601"})
    supplier_id = created.json()["id"]

    assert client.delete(f"/suppliers/{supplier_id}").status_code == 204
    assert client.get(f"/suppliers/{supplier_id}").status_code == 404