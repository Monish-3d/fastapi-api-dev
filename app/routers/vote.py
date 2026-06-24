from fastapi import APIRouter, status, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from ..database import get_db
from ..oauth2 import get_current_user
from .. import schemas
from .. import models

router = APIRouter(prefix='/vote', tags=['votes'])


@router.post('/', status_code=status.HTTP_201_CREATED)
def vote(vote: schemas.Vote, db: Session = Depends(get_db), current_user: int = Depends(get_current_user)):

    post = db.query(models.Posts).where(models.Posts.id == vote.post_id).first()

    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='post does not exist')

    query = db.query(models.Vote).where(models.Vote.post_id == vote.post_id, models.Vote.user_id == current_user.id)
    found_vote = query.first()

    if vote.dir == 1:
        if found_vote is None:
            new_vote = models.Vote(user_id= current_user.id, post_id= vote.post_id)
            db.add(new_vote)
            db.commit()
            return {'message': 'voted successfully'}
        else:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='you have already voted on this post')
    else:
        if found_vote is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='no vote present to remove')
        else:
            query.delete(synchronize_session=False)
            db.commit()
            return{'message':'vote removed'}

        

