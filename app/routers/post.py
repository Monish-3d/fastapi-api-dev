from .. import schemas
from sqlalchemy import func
from sqlalchemy.orm import Session
from typing import List, Optional
from ..database import get_db
from fastapi import Path, HTTPException, status, Response, Depends, APIRouter
from .. import models, oauth2

router = APIRouter(prefix='/posts', tags=['Posts'])

@router.get('/', response_model=List[schemas.PostOut])
#@router.get('/')
def posts(db: Session = Depends(get_db), current_user: models.User =  Depends(oauth2.get_current_user), limit: int = 10, skip: int = 0, search: Optional[str] = ""):
    # with conn.cursor() as cur:
    #     cur.execute("""SELECT * FROM posts""")
    #     posts = cur.fetchall()

    #posts = db.query(models.Posts).where(models.Posts.title.contains(search)).limit(limit).offset(skip).all() # in tutorial it had limit(limit).all()

    posts = db.query(models.Posts, func.count(models.Vote.post_id).label("likes")).join(models.Vote,models.Vote.post_id == models.Posts.id, isouter=True).group_by(models.Posts.id).where(models.Posts.title.contains(search)).limit(limit).offset(skip).all()
    return posts

    # row = results.first()

    # print(row._mapping.keys())
    # return [
    #     {
    #         "post": row[0],
    #         "votes": row[1]
    #     }
    #     for row in results
    # ]


@router.get('/{id}', response_model=schemas.PostOut)
def get_post(id: int = Path(...), db: Session = Depends(get_db), current_user: int =  Depends(oauth2.get_current_user)):

    # with conn.cursor() as cur:
    #     cur.execute("""SELECT * FROM posts WHERE id=%s""", (id,))
    #     post = cur.fetchone()

    #post = db.query(models.Posts).where(models.Posts.id == id).first()

    post = db.query(models.Posts, func.count(models.Vote.post_id).label("likes")).join(models.Vote,models.Vote.post_id == models.Posts.id, isouter=True).group_by(models.Posts.id).where(models.Posts.id == id).first()
    # post = find_post(id)

    if post is None:
        raise HTTPException(status_code=404, detail=f'post with given id:{id} not found')

    return post

@router.post('/create', status_code= status.HTTP_201_CREATED, response_model=schemas.Post)
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db), current_user: int =  Depends(oauth2.get_current_user)):
    # title = post.title, content = post.content, published = post.published,  rating = post.rating
    # post_dict = post.model_dump(mode='json')
    # post_dict['id'] = randrange(0,100000)
    # id = post_dict['id']
    # my_posts.append(post_dict)

    # with conn.cursor() as cur:
    #     cur.execute("""INSERT INTO posts(title,content,published) VALUES(%s, %s, %s) RETURNING *""", (post.title, post.content,post.published))
    #     new_post = cur.fetchall()
    #     conn.commit()

    #new_post = models.Posts(title=post.title, content=post.content,published=post.published)
    
    new_post = models.Posts(user_id = current_user.id, **post.model_dump(mode='json'))
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@router.put('/update/{id}', response_model=schemas.Post)
def update_post(id: int, post: schemas.PostCreate, db: Session = Depends(get_db), current_user: int =  Depends(oauth2.get_current_user)):

    # with conn.cursor() as cur:
    #     cur.execute("""UPDATE posts SET title=%s,content=%s,published=%s WHERE id=%s RETURNING *""",(post.title, post.content, post.published, id))
    #     updated_post = cur.fetchone()
    #     conn.commit()
    
    # index = find_index(id)

    query = db.query(models.Posts).where(models.Posts.id == id)
    current_post = query.first()

    if current_post is None:
        raise HTTPException(status_code=404, detail=f'post with given id:{id} not found')
    if current_post.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Not authorized to perform the requested action')

    query.update(post.model_dump(mode='json'), synchronize_session=False)
    db.commit()

    # post_dict = post.model_dump(mode='json')
    # post_dict['id'] = id

    # my_posts[index] = post_dict
    return query.first()


@router.delete('/delete/{id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id : int = Path(...), db: Session = Depends(get_db), current_user: int =  Depends(oauth2.get_current_user)):
    # with conn.cursor() as cur:
    #     cur.execute("""DELETE FROM posts WHERE id=%s RETURNING *""", (id,))
    #     deleted_post = cur.fetchone()
    #     conn.commit()

    # post = delete_id(id)

    query = db.query(models.Posts).where(models.Posts.id == id)
    post = query.first()

    if post is None:
        raise HTTPException(status_code=404, detail=f'post with given id:{id} not found')
    if post.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Not authorized to perform the requested action')

    query.delete(synchronize_session=False)
    db.commit()

    #return{'data' : deleted_post}
    return Response(status_code=status.HTTP_204_NO_CONTENT)
