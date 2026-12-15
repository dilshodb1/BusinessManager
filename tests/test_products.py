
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

def test_search_products(client):
    client.post("/products/", json={
        "name": "Gaming Laptop",
        "price": 1200,
        "quantity": 5
    })
    client.post("/products/", json={
        "name": "Office Chair",
        "price": 150,
        "quantity": 10
    })

    response = client.get("/products/?search=laptop")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Gaming Laptop"


def test_filter_products_by_price(client):
    client.post("/products/", json={
        "name": "Keyboard",
        "price": 50,
        "quantity": 10
    })
    client.post("/products/", json={
        "name": "Monitor",
        "price": 300,
        "quantity": 5
    })
    client.post("/products/", json={
        "name": "Laptop",
        "price": 1200,
        "quantity": 3
    })

    response = client.get(
        "/products/?min_price=100&max_price=500"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Monitor"


def test_filter_products_by_quantity(client):
    client.post("/products/", json={
        "name": "Mouse",
        "price": 25,
        "quantity": 2
    })
    client.post("/products/", json={
        "name": "Keyboard",
        "price": 50,
        "quantity": 15
    })

    response = client.get("/products/?min_quantity=10")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Keyboard"


def test_products_pagination(client):
    for i in range(5):
        client.post("/products/", json={
            "name": f"Product {i}",
            "price": 100 + i,
            "quantity": 10
        })

    response = client.get("/products/?skip=2&limit=2")

    assert response.status_code == 200
    assert len(response.json()) == 2
    assert response.json()[0]["name"] == "Product 2"
    assert response.json()[1]["name"] == "Product 3"


def test_sort_products_by_price(client):
    client.post("/products/", json={
        "name": "Expensive",
        "price": 500,
        "quantity": 5
    })
    client.post("/products/", json={
        "name": "Cheap",
        "price": 50,
        "quantity": 10
    })
    client.post("/products/", json={
        "name": "Medium",
        "price": 200,
        "quantity": 7
    })

    response = client.get(
        "/products/?sort_by=price&order=asc"
    )

    assert response.status_code == 200

    prices = [product["price"] for product in response.json()]
    assert prices == [50, 200, 500]


def test_invalid_sort_field(client):
    response = client.get("/products/?sort_by=password")

    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid sort field"


def test_invalid_pagination_limit(client):
    response = client.get("/products/?limit=0")

    assert response.status_code == 422
