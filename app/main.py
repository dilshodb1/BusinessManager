
from fastapi import FastAPI, HTTPException

from app.database import get_connection, create_tables
from app.models import ProductCreate

app = FastAPI()

# Database jadvalini yaratish
create_tables()


@app.get("/")
def home():
    return {"message": "BusinessManager API ishlayapti"}


# Barcha mahsulotlarni olish
@app.get("/products")
def get_products():
    connection = get_connection()

    products = connection.execute(
        "SELECT * FROM products"
    ).fetchall()

    connection.close()

    return [dict(product) for product in products]


# Yangi mahsulot yaratish
@app.post("/products")
def create_product(product: ProductCreate):
    connection = get_connection()

    cursor = connection.execute(
        """
        INSERT INTO products (name, price, quantity)
        VALUES (?, ?, ?)
        """,
        (product.name, product.price, product.quantity)
    )

    connection.commit()

    product_id = cursor.lastrowid

    new_product = connection.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    ).fetchone()

    connection.close()

    return dict(new_product)


# Mahsulotni ID orqali olish
@app.get("/products/{product_id}")
def get_product(product_id: int):
    connection = get_connection()

    product = connection.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    ).fetchone()

    connection.close()

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return dict(product)


# Mahsulotni yangilash
@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: ProductCreate):
    connection = get_connection()

    cursor = connection.execute(
        """
        UPDATE products
        SET name = ?, price = ?, quantity = ?
        WHERE id = ?
        """,
        (
            updated_product.name,
            updated_product.price,
            updated_product.quantity,
            product_id
        )
    )

    connection.commit()

    if cursor.rowcount == 0:
        connection.close()
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    product = connection.execute(
        "SELECT * FROM products WHERE id = ?",
        (product_id,)
    ).fetchone()

    connection.close()

    return dict(product)


# Mahsulotni o'chirish
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    connection = get_connection()

    cursor = connection.execute(
        "DELETE FROM products WHERE id = ?",
        (product_id,)
    )

    connection.commit()

    if cursor.rowcount == 0:
        connection.close()
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    connection.close()

    return {
        "message": "Product deleted successfully"
    }
