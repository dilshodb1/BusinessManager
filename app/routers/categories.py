
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Category, Product
from app.schemas import CategoryCreate, CategoryResponse, ProductResponse


router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


# Barcha kategoriyalarni olish
@router.get("/", response_model=list[CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    return db.query(Category).order_by(Category.id.asc()).all()


# Yangi kategoriya yaratish
@router.post(
    "/",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED
)
def create_category(
    category: CategoryCreate,
    db: Session = Depends(get_db)
):
    existing_category = db.query(Category).filter(
        Category.name == category.name
    ).first()

    if existing_category:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Category already exists"
        )

    new_category = Category(
        name=category.name,
        description=category.description
    )

    db.add(new_category)
    db.commit()
    db.refresh(new_category)

    return new_category


# Kategoriya ichidagi barcha mahsulotlarni olish
@router.get(
    "/{category_id}/products",
    response_model=list[ProductResponse]
)
def get_category_products(
    category_id: int,
    db: Session = Depends(get_db)
):
    category = db.get(Category, category_id)

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    products = db.query(Product).filter(
        Product.category_id == category_id
    ).order_by(Product.id.asc()).all()

    return products


# Bitta kategoriyani ID orqali olish
@router.get("/{category_id}", response_model=CategoryResponse)
def get_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    category = db.get(Category, category_id)

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    return category


# Kategoriyani yangilash
@router.put("/{category_id}", response_model=CategoryResponse)
def update_category(
    category_id: int,
    updated_category: CategoryCreate,
    db: Session = Depends(get_db)
):
    category = db.get(Category, category_id)

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    existing_category = db.query(Category).filter(
        Category.name == updated_category.name,
        Category.id != category_id
    ).first()

    if existing_category:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Category name already exists"
        )

    category.name = updated_category.name
    category.description = updated_category.description

    db.commit()
    db.refresh(category)

    return category


# Kategoriyani o'chirish
@router.delete("/{category_id}")
def delete_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    category = db.get(Category, category_id)

    if category is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )

    # Mahsulotlarni saqlab qolamiz, faqat kategoriyadan ajratamiz
    db.query(Product).filter(
        Product.category_id == category_id
    ).update(
        {Product.category_id: None},
        synchronize_session="fetch"
    )

    db.delete(category)
    db.commit()

    return {
        "message": "Category deleted successfully",
        "products_preserved": True
    }
