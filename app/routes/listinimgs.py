from sqlalchemy.orm import Session
from app.models import *
from app.schemas import *
from app.database import *
from app.utils.jwt_handler import *
from fastapi import APIRouter, HTTPException, Depends, status
from app import models


router = APIRouter()

@router.post("/listings", response_model=ListingResponse)
def create_listining(list:ListingCreate, db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    new_listining = Listing(**list.dict(), owner_id = current_user.id)
    db.add(new_listining)
    db.commit()
    db.refresh(new_listining)
    return new_listining





@router.get("/listings", response_model=list[ListingResponse])
def get_listining(list:ListingCreate, db:Session = Depends(get_db)):
    return db.query(models.Listing).all()


