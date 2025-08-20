from sqlalchemy import String, Column, Integer, ForeignKey, DateTime,Text,Float
from app.database import Base
from sqlalchemy.orm import relationship
from datetime import datetime




class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key = True)
    username = Column(String, nullable = False)
    email = Column(String, nullable = False)
    password = Column(String, nullable = False)


    role = Column(String, default="buyer") 
    wallet_balance = Column(Float, default=0.0)

    listings = relationship("Listing", back_populates="owner")
    reviews = relationship("Review", back_populates="user")

class Listing(Base):
    __tablename__ = "listings"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    price = Column(Float)
    category = Column(String)
    owner_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="listings")

class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    buyer_id = Column(Integer, ForeignKey("users.id"))
    listing_id = Column(Integer, ForeignKey("listings.id"))
    status = Column(String, default="pending")
    created_at = Column(DateTime, default=datetime.utcnow) 

class Review(Base):
    __tablename__ = "reviews"
    id = Column(Integer, primary_key=True, index=True)
    rating = Column(Integer)
    comment = Column(Text)
    user_id = Column(Integer, ForeignKey("users.id"))
    listing_id = Column(Integer, ForeignKey("listings.id"))

    user = relationship("User", back_populates="reviews")