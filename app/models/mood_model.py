from sqlalchemy import Integer,Column,String,ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Mood(Base):
    __tablename__='moods'

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    description=Column(String,nullable=True)

    user_id=Column(Integer,ForeignKey('users.id'))

    user=relationship("User",back_populates='mood')

    song=relationship("Song",back_populates="mood")
    moodlog=relationship("MoodLog",back_populates="mood")