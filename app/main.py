from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from . import models
from .database import engine
from .routers import post, user, auth, vote
from .config import settings

# models.Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# my_posts = [{'title' : 'title of post 1' , 'content' : 'content of post 1', 'id' : 1},
#             {'title' : 'my favorite foods', 'content' : 'i like pizza', 'id' : 2}]


# def find_post(id):
#     for dicts in my_posts:
#         if dicts['id'] == id:
#             return dicts
        
# def find_index(id):
#     for i, p in enumerate(my_posts):
#         if p['id'] == id:
#             return i

# def delete_id(id):
#     for p in my_posts:
#         if p['id'] == id:
#             my_posts.remove(p)
#             return id

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)
        
@app.get('/')
async def home():
    return {'message': 'Hello World'}

# @app.get('/orm')
# def test_endpoint(db: Session = Depends(get_db)):
#     posts = db.query(models.Posts).all()
#     return {'data' : posts}
