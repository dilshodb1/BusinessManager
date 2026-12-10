
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Mahsulot yaratish va yangilash uchun model
class ProductCreate(BaseModel):
    name: str
    price: float
    quantity: int


# Hozircha mahsulotlar xotirada saqlanadi
products = []

# Keyingi mahsulot uchun ID
next_product_id = 1


@app.get("/")
def home():
    return {"message": "BusinessManager API ishlayapti"}


# Barcha mahsulotlarni olish
@app.get("/products")
def get_products():
    return products


# Yangi mahsulot yaratish
@app.post("/products")
def create_product(product: ProductCreate):
    global next_product_id

    new_product = {
        "id": next_product_id,
        **product.model_dump()
    }

    products.append(new_product)
    next_product_id += 1

    return new_product


# Mahsulotni ID orqali yangilash
@app.put("/products/{product_id}")
def update_product(product_id: int, updated_product: ProductCreate):

    for index, product in enumerate(products):
        if product["id"] == product_id:

            products[index] = {
                "id": product_id,
                **updated_product.model_dump()
            }

            return products[index]

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )


# Mahsulotni ID orqali o'chirish
@app.delete("/products/{product_id}")
def delete_product(product_id: int):

    for index, product in enumerate(products):
        if product["id"] == product_id:

            deleted_product = products.pop(index)

            return {
                "message": "Product deleted successfully",
                "product": deleted_product
            }

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )
