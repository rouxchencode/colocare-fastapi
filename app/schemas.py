from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr
from typing import Optional


class FoodBase(BaseModel):
    food_name: str
    crude_fiber: float
    fat_ratio: float
    gas_label: bool = False


class FoodCreate(FoodBase):
    pass


class FoodResponse(FoodBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime | None = None
    updated_at: datetime | None = None


class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    created_at: datetime 


class UserLogin(BaseModel):
    email: EmailStr
    password: str



class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    id: Optional[int] = None
