from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI

from .database import engine, Base
from . import models
from .routers import foods, auth, user

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ColoCare API")
app.add_middleware(CORSMiddleware, allow_origins=["http://127.0.0.1:5500", "http://localhost:5500","http://127.0.0.1:5173", "http://localhost:5173"], allow_methods=["*"], allow_headers=["*"])
app.include_router(foods.router)
app.include_router(auth.router)
app.include_router(user.router)