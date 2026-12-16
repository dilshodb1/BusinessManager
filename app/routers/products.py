
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Product, Category
from app.schemas import ProductCreate, ProductResponse


router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


# Barcha mahsulotlarni olish
# Search, filtering, pagination va sorting
@router.get("/", response_model=list[ProductResponse])
def get_products(
    search: str | None = None,
    min_price: float | None = Query(default=None, ge=0),
    max_price: float | None = Query(default=None, ge=0),
    min_quantity: int | None = Query(default=None, ge=0),
    category_id: int | None = Query(default=None, ge=1),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    sort_by: str = "id",
    order: str = "asc",
    db: Session = Depends(get_db)
):
    query = db.query(Product)

    # Search
    if search:
        query = query.filter(
            Product.name.ilike(f"%{search}%")
        )

    # Filtering
    if min_price is not None:
        query = query.filter(Product.price >= min_price)

    if max_price is not None:
        query = query.filter(Product.price <= max_price)

    if min_quantity is not None:
        query = query.filter(Product.quantity >= min_quantity)

    # Category filtering
    if category_id is not None:
        query = query.filter(Product.category_id == category_id)

    # Sorting
    allowed_sort_fields = {
        "id": Product.id,
        "name": Product.name,
        "price": Product.price,
        "quantity": Product.quantity
    }

    if sort_by not in allowed_sort_fields:
        raise HTTPException(
            status_code=400,
            detail="Invalid sort field"
        )

    if order not in ["asc", "desc"]:
        raise HTTPException(
            status_code=400,
            detail="Order must be 'asc' or 'desc'"
        )

    sort_column = allowed_sort_fields[sort_by]

    if order == "desc":
        query = query.order_by(sort_column.desc())
    else:
        query = query.order_by(sort_column.asc())

    # Pagination
    products = query.offset(skip).limit(limit).all()

    return products


# Yangi mahsulot yaratish
@router.post(
    "/",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    # Kategoriya mavjudligini tekshirish
    if product.category_id is not None:
        category = db.get(Category, product.category_id)

        if category is None:
            raise HTTPException(
                status_code=404,
                detail="Category not found"
            )

    new_product = Product(
        name=product.name,
        price=product.price,
        quantity=product.quantity,
        category_id=product.category_id
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


# Bitta mahsulotni ID orqali olish
@router.get("/{product_id}", response_model=ProductResponse)
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    product = db.get(Product, product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


# Mahsulotni yangilash
@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    updated_product: ProductCreate,
    db: Session = Depends(get_db)
):
    product = db.get(Product, product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    # Yangi kategoriya mavjudligini tekshirish
    if updated_product.category_id is not None:
        category = db.get(Category, updated_product.category_id)

        if category is None:
            raise HTTPException(
                status_code=404,
                detail="Category not found"
            )

    product.name = updated_product.name
    product.price = updated_product.price
    product.quantity = updated_product.quantity
    product.category_id = updated_product.category_id

    db.commit()
    db.refresh(product)

    return product


# Mahsulotni o'chirish
@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    product = db.get(Product, product_id)

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    db.delete(product)
    db.commit()

    return {
        "message": "Product deleted successfully"
    }
