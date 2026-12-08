from fastapi import APIRouter

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

products = []

@router.get("/")
def get_products():
    return products


@router.post("/")
def create_product(product: dict):
    products.append(product)
    return {
        "message": "Product created successfully",
        "product": product
    }

