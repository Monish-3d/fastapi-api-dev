from .. import schemas, utils
from sqlalchemy.orm import Session
from ..database import get_db
from fastapi import HTTPException, status, Response, Depends, APIRouter
from .. import models

router = APIRouter(prefix="/users", tags=['Users'])

@router.post('/create', status_code= status.HTTP_201_CREATED, response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):

    hashed_password = utils.hash(user.password)
    user.password = hashed_password

    new_user = models.User(**user.model_dump(mode='json'))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.get("/{id}", response_model=schemas.UserOut)
def get_user(id: int, db: Session = Depends(get_db)):
    user_info = db.query(models.User).where(models.User.id == id).first()

    if not user_info:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with {id} does not exist")
    
    return user_info
    
