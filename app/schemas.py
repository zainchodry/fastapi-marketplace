from pydantic import BaseModel, EmailStr
from typing import Optional



class UserCreate(BaseModel):
    username:str
    email:EmailStr
    password:str
    role: Optional[str] = "buyer"



class UserOut(BaseModel):
    id:int
    username:str
    email:EmailStr
    role:str
    wallet_balance:float

    class Config:
        orm_mode = True



class Token(BaseModel):
    access_token:str
    token_type:str = "bearer"





class ListingCreate(BaseModel):
    title: str
    description: str
    price: float
    category: str


class ListingResponse(ListingCreate):
    id: int
    owner_id: int
    class Config:
        orm_mode = True

class OrderCreate(BaseModel):
    listing_id: int


class OrderResponse(BaseModel):
    id: int
    buyer_id: int
    listing_id: int
    status: str
    class Config:
        orm_mode = True


class ReviewCreate(BaseModel):
    rating: int
    comment: str
    listing_id: int


class ReviewResponse(ReviewCreate):
    id: int
    user_id: int
    class Config:
        orm_mode = True