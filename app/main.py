from fastapi import FastAPI
from app.routes import users, orders, reviews, listinimgs
from app.database import *

app = FastAPI()

Base.metadata.create_all(engine)


app.include_router(users.router)
app.include_router(orders.router)
app.include_router(reviews.router)
app.include_router(listinimgs.router)








