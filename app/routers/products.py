from fastapi import APIRouter
from app.schemas.product import ProductCreate

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

products = []


@router.get("/")
def get_products():
    return products


@router.post("/")
def create_product(product: ProductCreate):

    product_data = product.model_dump()

    products.append(product_data)

    return {
        "message": "Product created successfully",
        "product": product_data
    }