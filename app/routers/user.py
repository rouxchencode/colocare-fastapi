
from fastapi import APIRouter, Depends, status, HTTPException, Response
from sqlalchemy.orm import Session

from .. import database, schemas,  models, utils


router = APIRouter(tags=['Users'])


@router.post('/users', status_code= status.HTTP_201_CREATED, response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):

    # hash the password - user.password
    # hashed_password = utils.hash(user.password)
    # user.password = hashed_password 
    # user.password = utils.hash(user.password)

    hashed_password =utils.hash(user.password)
    user.password = hashed_password

    new_user = models.User(**user.model_dump())
    db.add(new_user )
    db.commit()
    db.refresh(new_user )

    return new_user