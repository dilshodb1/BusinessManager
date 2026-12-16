
from pydantic import BaseModel, ConfigDict, Field


# PRODUCT SCHEMAS

class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    category_id: int | None = Field(default=None, gt=0)


class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    quantity: int
    category_id: int | None = None

    model_config = ConfigDict(from_attributes=True)


# CATEGORY SCHEMAS

class CategoryCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    description: str | None = Field(default=None, max_length=255)


class CategoryResponse(BaseModel):
    id: int
    name: str
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)
