from pydantic import BaseModel,EmailStr

class UserDetail(BaseModel):
    email:EmailStr
    password:str
   