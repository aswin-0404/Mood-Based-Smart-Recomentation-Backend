from fastapi import HTTPException
from sqlalchemy.orm import Session
from collections import Counter
from datetime import timedelta,datetime

from app.models.log_models import MoodLog
from app.models.mood_model import Mood

def get_trends_service(current_user, db : Session):
    try:
        logs=db.query(MoodLog).filter(
            MoodLog.user_id == current_user.id
        ).all()

        if not logs:
            raise HTTPException(status_code=404,detail="logs Not found")

        mood_ids=[log.mood_id for log in logs]

        mood_count=Counter(mood_ids)

        result={}

        for mood_id,count in mood_count.items():

            mood=db.query(Mood).filter(
                Mood.id == mood_id
            ).first()

            if mood:
                result[mood.name] = count

        return result
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

def get_log_activity_service(current_user,db:Session):
    try:
        logs=db.query(MoodLog).filter(
            MoodLog.user_id == current_user.id
        ).all()

        total_logs=len(logs)

        if total_logs ==0:
            return {"message":"No activities Yet"}
        
        moods_ids=[log.mood_id for log in logs]

        mood_counts=Counter(moods_ids)

        common_mood_id=mood_counts.most_common(1)[0][0]

        mood=db.query(Mood).filter(
            Mood.id == common_mood_id
        ).first()


        one_week_ago=datetime.utcnow() - timedelta(days=7)

        weekly_log=db.query(MoodLog).filter(
            MoodLog.user_id==current_user.id,
            MoodLog.logged_at >=one_week_ago
        ).count()

        return{
            "total_logs":total_logs,
            "most_logged_mood":mood.name if mood else None,
            "this_week_logs":weekly_log
        }
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    



