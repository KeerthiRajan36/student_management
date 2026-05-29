from sqlalchemy import Column, Integer, String
from app.database.base import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer,primary_key=True,index=True)
    name = Column(String(100))
    email = Column (String(100),unique=True)
    age = Column(Integer)

    