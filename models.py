
from sqlalchemy import Column,INTEGER,TEXT,String
from database import Base

class usertable(Base):
    __tablename__="User_detail"

    id=Column(INTEGER,primary_key=True,index=True)
    email=Column(String(255),unique=True,index=True,nullable=False)
    hashed_password=Column(String(255),nullable=False)

