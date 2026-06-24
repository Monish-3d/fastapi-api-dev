from pydantic import BaseModel, Field, EmailStr
from typing import Literal, Annotated, Optional
from datetime import datetime

# class Post(BaseModel):
    
#     # rating : Annotated[Optional[int], Field(default=None, description='the rating given to the post')]

class PostBase(BaseModel):
    title : Annotated[str, Field(..., description='the title of the post')]
    content : Annotated[str, Field(..., description='the content of the post')]
    published : Annotated[bool, Field(default=True, description='whether the post is published or private')]

class PostCreate(PostBase):
    pass


class UserCreate(BaseModel):
    email : Annotated[EmailStr, Field(...,description='the email provided by the user for registering')]
    password : Annotated[str, Field(...,description='the password provided by the user for registering')]

class UserOut(BaseModel):
    id : Annotated[int, Field(...)]
    email : Annotated[EmailStr, Field(...)]
    created_at: Annotated[datetime, Field(...)]

    class Config:
        #orm_mode = True
        from_attributes = True

class UserCredentials(BaseModel):
    email : Annotated[EmailStr, Field(...,description='the email provided by the user for registering')]
    password : Annotated[str, Field(...,description='the password provided by the user for registering')]


class Post(PostBase):
    id: Annotated[int, Field(...)]
    created_at: Annotated[datetime, Field(...)]
    user_id: Annotated[int, Field(...)]
    owner: UserOut

    class Config:
        #orm_mode = True
        from_attributes = True

class PostOut(BaseModel):
    Posts: Post
    likes: int

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: Annotated[str, Field(...)]
    token_type: Annotated[str, Field(...)]

class tokenData(BaseModel):
    id: Optional[int] = None


class Vote(BaseModel):
    post_id: Annotated[int, Field(..., description='id of the post')]
    dir: Annotated[int, Field(..., le=1, ge=0)]
    