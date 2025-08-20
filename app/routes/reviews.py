from sqlalchemy.orm import Session
from app.database import *
from app.models import *
from app.schemas import *
from app import models 
from app.utils.jwt_handler import *
from fastapi import APIRouter, HTTPException, Depends, status



router = APIRouter()




@router.post("/reviews", response_model=ReviewResponse)
def reviews_create(review:ReviewCreate,db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    new_review = Review(**review.dict(),user_id = current_user.id)
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    return new_review





@router.get("/reviews", response_model=list[ReviewResponse])
def get_review(db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    return db.query(models.Review).filter(models.Review.user_id == current_user.id).all()




