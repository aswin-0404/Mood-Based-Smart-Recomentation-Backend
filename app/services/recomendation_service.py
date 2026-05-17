from collections import Counter

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.log_models import MoodLog
from app.models.song_model import Song

def get_recomentation_service(current_user,db:Session):
    try:

        logs=db.query(MoodLog).filter(
            MoodLog.user_id == current_user.id
        ).order_by(
            MoodLog.logged_at.desc()
        ).limit(20).all()

        if not logs:
            return{"message":"Logs not found"}
        
        mood_ids=[mood.mood_id for mood in logs]

        mood_freq=Counter(mood_ids)

        top_mood_ids=[mood_id for mood_id,count in mood_freq.most_common(3)]
        
        
        songs=db.query(Song).filter(
            Song.mood_id.in_(top_mood_ids),
            Song.user_id == current_user.id
        ).all()

        return songs
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))