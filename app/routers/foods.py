import select

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from .. import models, schemas, oauth2
from ..database import get_db

router = APIRouter(prefix="/foods", tags=["foods"])


@router.get("/", response_model=list[schemas.FoodResponse])
def list_foods(db: Session = Depends(get_db)):
    return db.query(models.Food).all()


@router.get("/search", response_model=list[schemas.FoodResponse])
def search_foods(keyword: str, db: Session = Depends(get_db)):
    return db.query(models.Food).filter(models.Food.food_name.ilike(f"%{keyword}%")).all()


@router.get("/with-owner", response_model=list[dict])
def list_food_with_owner(db: Session = Depends(get_db)):
    rows = db.query(models.Food, models.User).join(models.User, models.User.id == models.Food.owner_id).all()
    result = []
    for food, user in rows:
        result.append({"food_name": food.food_name, "owner_email": user.email})
    return result



@router.get("/count-by-user")
def count_user_foods(db: Session = Depends(get_db)):
    rows = db.query(models.User.email, func.count(models.Food.id)).outerjoin(models.Food, models.User.id == models.Food.owner_id).group_by(models.User.id).all()
    result = []
    for email, count in rows:
        result.append({"owner_email": email, "food_count": count})
    return result
    
    




@router.get("/{food_id}", response_model=schemas.FoodResponse)
def get_food(food_id: int, db: Session = Depends(get_db)):
    food = db.get(models.Food, food_id)
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")
    return food


@router.post("/", response_model=schemas.FoodResponse, status_code=201)
def create_food(data: schemas.FoodCreate, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    # print(current_user.id)
    food = models.Food(**data.model_dump(), owner_id=current_user.id)
    db.add(food)
    db.commit()
    db.refresh(food)
    return food


@router.put("/{food_id}", response_model=schemas.FoodResponse)
def update_food(food_id: int, data: schemas.FoodCreate, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    food = db.query(models.Food).filter(models.Food.id == food_id, models.Food.owner_id == current_user.id).first()
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")
    for key, value in data.model_dump().items():
        setattr(food, key, value)
    db.commit()
    db.refresh(food)
    return food


@router.delete("/{food_id}", status_code=204)
def delete_food(food_id: int, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    food = db.get(models.Food, food_id)
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")
    db.delete(food)
    db.commit()



