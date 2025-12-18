from sqlalchemy import Column, Integer, String
from database import Base

class StudentModel(Base):
    __tablename__ = "student"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    age = Column(Integer)
    grade = Column(String)