# |-- POST /signup
# ├── POST /login
# ├── GET /me
# └── GET /profile (protected) 
from auth import hashpassword
from schemas import UserDetail
from database import get_db
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
router=APIRouter()

@router.post("/signup")
def signup(User:UserDetail,db:Session=Depends(get_db)):
    
    # select * from User_detail where email="username"
    # if found 
    existing_user = db.query(User).filter(User.email ==User.email).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="User Already Exists!"

        )
    
    # else 
    hashed=hashpassword(User.password)
    # now creating object for database
    new_user=User(
        email=User.email,
        hashed_password=hashed
    )
    # save this user
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
       "message": "User created successfully!"
    }
  

@router.post("/login")
def login():
    pass


router.get('/me')
def me():
    pass


router.get('/profile')
def profile():
    pass
