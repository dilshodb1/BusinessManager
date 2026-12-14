
def test_create_product(client):
    response = client.post(
        "/products/",
        json={
            "name": "Gaming Laptop",
            "price": 1500,
            "quantity": 10
        }
    )

    assert response.status_code == 201

    data = response.json()
    assert data["name"] == "Gaming Laptop"
    assert data["price"] == 1500
    assert data["quantity"] == 10
    assert "id" in data


def test_get_products(client):
    client.post(
        "/products/",
        json={
            "name": "Mouse",
            "price": 25,
            "quantity": 50
        }
    )

    response = client.get("/products/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Mouse"


def test_get_product_not_found(client):
    response = client.get("/products/999")

    assert response.status_code == 404


def test_update_product(client):
    create_response = client.post(
        "/products/",
        json={
            "name": "Keyboard",
            "price": 50,
            "quantity": 20
        }
    )

    product_id = create_response.json()["id"]

    response = client.put(
        f"/products/{product_id}",
        json={
            "name": "Mechanical Keyboard",
            "price": 100,
            "quantity": 15
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Mechanical Keyboard"
    assert response.json()["price"] == 100


def test_delete_product(client):
    create_response = client.post(
        "/products/",
        json={
            "name": "Monitor",
            "price": 200,
            "quantity": 5
        }
    )

    product_id = create_response.json()["id"]

    response = client.delete(f"/products/{product_id}")

    assert response.status_code == 200

    get_response = client.get(f"/products/{product_id}")
    assert get_response.status_code == 404


def test_create_product_invalid_data(client):
    response = client.post(
        "/products/",
        json={
            "name": "Invalid Product",
            "price": "wrong"
        }
    )

    assert response.status_code == 422

def test_get_existing_product(client):
    create_response = client.post(
        "/products/",
        json={
            "name": "Laptop",
            "price": 1200,
            "quantity": 5
        }
    )

    product_id = create_response.json()["id"]

    response = client.get(f"/products/{product_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Laptop"


def test_update_product_not_found(client):
    response = client.put(
        "/products/999",
        json={
            "name": "New Product",
            "price": 100,
            "quantity": 10
        }
    )

    assert response.status_code == 404


def test_delete_product_not_found(client):
    response = client.delete("/products/999")

    assert response.status_code == 404


def test_create_product_missing_field(client):
    response = client.post(
        "/products/",
        json={
            "name": "Phone",
            "price": 500
        }
    )

    assert response.status_code == 422
