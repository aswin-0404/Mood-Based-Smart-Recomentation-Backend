from sqlalchemy import Column,ForeignKey,Integer,DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database import Base

class MoodLog(Base):
    __tablename__='mood_logs'

    id=Column(Integer,primary_key=True,index=True)

    mood_id=Column(Integer,ForeignKey("moods.id"))
    user_id=Column(Integer,ForeignKey("users.id"))

    logged_at=Column(DateTime,default=datetime.utcnow)

    mood=relationship('Mood',back_populates='moodlog')
    user=relationship('User',back_populates='moodlog')
