from pydantic import BaseModel, ConfigDict,Field, EmailStr
from datetime import datetime


# for the databse
class UserBase(BaseModel):
    Username :str = Field(min_length=1, max_length=50)
    email:EmailStr=Field(max_length=120)
    
    
class UserCreate(UserBase):
    pass


class UserResponse(UserBase):
    model_config=ConfigDict(from_attributes=True)
     
    id: int
    image_file:str|None
    image_path: str








class PostBase(BaseModel):
    title:str=Field(min_length=1, max_length=100)
    content:str=Field(min_length=1)

    
    

class PostCreate(PostBase):
    user_id:int


# these are used  for the response by the Server
class PostResponse(PostBase):
    #this is used to tell pydantic to read from attribute
    #since the data is Json , but reading from the database - pydantic will fail - 
    #hence we need it
    model_config=ConfigDict(from_attributes=True)
    
    id:int
    user_id:int
    date_posted: datetime
    author : UserResponse
    






    