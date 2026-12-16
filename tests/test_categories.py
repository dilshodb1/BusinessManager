
# Kategoriya yaratish
def test_create_category(client):
    response = client.post(
        "/categories/",
        json={
            "name": "Electronics",
            "description": "Electronic devices"
        }
    )

    assert response.status_code == 201
    data = response.json()

    assert data["name"] == "Electronics"
    assert data["description"] == "Electronic devices"
    assert data["id"] is not None


# Barcha kategoriyalarni olish
def test_get_categories(client):
    client.post(
        "/categories/",
        json={"name": "Electronics", "description": "Devices"}
    )

    response = client.get("/categories/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Electronics"


# Bitta kategoriyani ID orqali olish
def test_get_category(client):
    create_response = client.post(
        "/categories/",
        json={"name": "Computers", "description": "PC devices"}
    )

    category_id = create_response.json()["id"]

    response = client.get(f"/categories/{category_id}")

    assert response.status_code == 200
    assert response.json()["name"] == "Computers"


# Mavjud bo'lmagan kategoriyani olish
def test_get_category_not_found(client):
    response = client.get("/categories/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Category not found"


# Kategoriyani yangilash
def test_update_category(client):
    create_response = client.post(
        "/categories/",
        json={"name": "Old Name", "description": "Old description"}
    )

    category_id = create_response.json()["id"]

    response = client.put(
        f"/categories/{category_id}",
        json={
            "name": "New Name",
            "description": "New description"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "New Name"
    assert response.json()["description"] == "New description"


# Mavjud bo'lmagan kategoriyani yangilash
def test_update_category_not_found(client):
    response = client.put(
        "/categories/999",
        json={"name": "New Name", "description": "Description"}
    )

    assert response.status_code == 404


# Takroriy kategoriya yaratishni tekshirish
def test_create_duplicate_category(client):
    client.post(
        "/categories/",
        json={"name": "Electronics", "description": "Devices"}
    )

    response = client.post(
        "/categories/",
        json={"name": "Electronics", "description": "Other devices"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Category already exists"


# Kategoriyani o'chirish
def test_delete_category(client):
    create_response = client.post(
        "/categories/",
        json={"name": "Accessories", "description": "Accessories"}
    )

    category_id = create_response.json()["id"]

    response = client.delete(f"/categories/{category_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "Category deleted successfully"

    check_response = client.get(f"/categories/{category_id}")
    assert check_response.status_code == 404


# Mavjud bo'lmagan kategoriyani o'chirish
def test_delete_category_not_found(client):
    response = client.delete("/categories/999")

    assert response.status_code == 404

# Kategoriya ichidagi mahsulotlarni olish
def test_get_category_products(client):
    category_response = client.post(
        "/categories/",
        json={"name": "Computers", "description": "PC devices"}
    )

    category_id = category_response.json()["id"]

    client.post(
        "/products/",
        json={
            "name": "Gaming Laptop",
            "price": 1500,
            "quantity": 5,
            "category_id": category_id
        }
    )

    response = client.get(
        f"/categories/{category_id}/products"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Gaming Laptop"


# Mavjud bo'lmagan kategoriyaning mahsulotlari
def test_get_products_from_missing_category(client):
    response = client.get("/categories/999/products")

    assert response.status_code == 404
    assert response.json()["detail"] == "Category not found"


# Kategoriya o'chirilganda mahsulot saqlanishini tekshirish
def test_delete_category_preserves_products(client):
    category_response = client.post(
        "/categories/",
        json={"name": "Electronics", "description": "Devices"}
    )

    category_id = category_response.json()["id"]

    product_response = client.post(
        "/products/",
        json={
            "name": "Monitor",
            "price": 300,
            "quantity": 10,
            "category_id": category_id
        }
    )

    product_id = product_response.json()["id"]

    delete_response = client.delete(
        f"/categories/{category_id}"
    )

    assert delete_response.status_code == 200

    product_check = client.get(f"/products/{product_id}")

    assert product_check.status_code == 200
    assert product_check.json()["name"] == "Monitor"
    assert product_check.json()["category_id"] is None
