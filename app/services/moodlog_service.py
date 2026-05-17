from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.mood_model import Mood
from app.models.log_models import MoodLog


def create_log_service(moodlog_data,current_user,db:Session):
    try:
        mood=db.query(Mood).filter(
            Mood.id == moodlog_data.mood_id,
            Mood.user_id == current_user.id
        ).first()

        if not mood:
            raise HTTPException(status_code=400,detail="Mood not found")
        
        new_log=MoodLog(
            user_id=current_user.id,
            mood_id=moodlog_data.mood_id
        )
        db.add(new_log)
        db.commit()
        db.refresh(new_log)

        return new_log
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

def get_all_logs_service(current_user,db:Session):
    try:
        logs=db.query(MoodLog).filter(
            MoodLog.user_id ==current_user.id
        ).order_by(
            MoodLog.logged_at.desc()
        ).all()

        return logs
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

def get_recent_log_service(current_user,db:Session):
    try:
        logs=db.query(MoodLog).filter(
            MoodLog.user_id== current_user.id
        ).order_by(
            MoodLog.logged_at.desc()
        ).limit(5).all()

        return logs
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

def delete_log_service(moodlog_id,current_user,db:Session):
    try:
        log=db.query(MoodLog).filter(
            MoodLog.id==moodlog_id,
            MoodLog.user_id == current_user.id
        ).first()

        if not log:
            raise HTTPException(status_code=404,detail="Log not found")
        
        db.delete(log)
        db.commit()

        return {"message":"log deleted succesfully"}
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))