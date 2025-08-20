from sqlalchemy.orm import Session
from app.models import *
from app.schemas import *
from app import models 
from fastapi import APIRouter, Depends, HTTPException, status
from app.database import *
from app.utils.jwt_handler import *




router = APIRouter()

@router.post("/orders", response_model=OrderResponse)
def add_orders(order:OrderCreate, db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    new_order = Order(
        buyer_id = current_user.id,
        listing_id = order.listing_id
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order



@router.get("/orders", response_model=list[OrderResponse])
def get_orders(db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    return db.query(models.Order).filter_by(Order.buyer_id == current_user.id)


