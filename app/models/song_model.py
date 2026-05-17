from sqlalchemy import Column,ForeignKey,Integer,String

from sqlalchemy.orm import relationship
from app.database import Base

class Song(Base):
    __tablename__='songs'

    id = Column(Integer,primary_key=True,index=True)
    title=Column(String,nullable=False)
    artist=Column(String,nullable=False)
    energy_level=Column(Integer,nullable=True)
    tags=Column(String,nullable=True)

    mood_id=Column(Integer,ForeignKey('moods.id'),nullable=False)
    user_id=Column(Integer,ForeignKey('users.id'),nullable=False)

    mood=relationship('Mood',back_populates='song')
    user=relationship('User',back_populates='song')
