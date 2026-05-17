from sqlalchemy import Column,Integer,String
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    __tablename__='users'

    id = Column(Integer,primary_key=True,index=True)
    username=Column(String,nullable=True)
    email=Column(String,unique=True,nullable=True)
    password=Column(String,nullable=True)

    mood = relationship("Mood",back_populates="user")
    song=relationship("Song",back_populates="user")
    moodlog=relationship("MoodLog",back_populates="user")