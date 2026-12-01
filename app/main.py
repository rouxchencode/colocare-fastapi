from fastapi import FastAPI

from .database import engine, Base
from . import models
from .routers import foods, auth, user

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ColoCare API")
app.include_router(foods.router)
app.include_router(auth.router)
app.include_router(user.router)