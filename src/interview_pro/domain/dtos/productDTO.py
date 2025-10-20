from pydantic import BaseModel, Field, PositiveFloat, ConfigDict
from typing import Optional

class ProductCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: str = Field(..., min_length=1, max_length=100)
    price: PositiveFloat = Field(..., gt=0)

class ProductUpdate(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    price: Optional[PositiveFloat] = Field(None, gt=0)

class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    price: PositiveFloat