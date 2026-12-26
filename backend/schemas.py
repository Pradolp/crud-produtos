from datetime import datetime
from enum import Enum  # noqa: F401
from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,  # noqa: F401
    PositiveFloat,
    field_validator,  # noqa: F401
)


class ProductBase(BaseModel):
    name: str
    description: str
    price: PositiveFloat
    categoria: str
    email_fornecedor: EmailStr


class ProductCreate(ProductBase):
    pass


class ProductResponse(ProductBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ProductUpdate(BaseModel):
    name: Optional[str] = None  # noqa: UP045
    description: Optional[str] = None  # noqa: UP045
    price: Optional[PositiveFloat] = None  # noqa: UP045
    categoria: Optional[str] = None  # noqa: UP045
    email_fornecedor: Optional[EmailStr] = None  # noqa: UP045
