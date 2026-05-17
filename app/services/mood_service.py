from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.mood_model import Mood

def create_mood_service(data,db:Session,current_user):
    try:
        new_mood=Mood(
            name=data.name,
            description=data.description,
            user_id=current_user.id
        )
        db.add(new_mood)
        db.commit()
        db.refresh(new_mood)

        return new_mood
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

def get_all_mood_service(current_user,db : Session):
    try:
        moods=db.query(Mood).filter(
            Mood.user_id == current_user.id
        ).all()

        if not moods:
            raise HTTPException (status_code=404,detail="No mood Found for this specific user")

        return moods
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

def get_single_mood_service(mood_id,current_user,db:Session):
    try:
        mood=db.query(Mood).filter(
            Mood.id == mood_id,
            Mood.user_id == current_user.id
        ).first()

        if not mood:
            raise HTTPException(status_code=404,detail="No mood found")
        
        return mood
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

def update_mood_service(mood_data,mood_id,current_user,db:Session):
    try:
        mood = db.query(Mood).filter(
            Mood.id == mood_id,
            Mood.user_id == current_user.id
        ).first()

        if not mood:
            raise HTTPException(status_code=404,detail="Mood not found")
        
        
        mood.name=mood_data.name
        mood.description = mood_data.description

        db.commit()
        db.refresh(mood)
        return mood
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    
def delete_mood_service(mood_id,current_user,db : Session):
    try:
        mood=mood = db.query(Mood).filter(
            Mood.id == mood_id,
            Mood.user_id == current_user.id
        ).first()

        if not mood:
            raise HTTPException(status_code=404,detail="Mood not found")
        
        db.delete(mood)
        db.commit()

        return {"message":"Mood deleted succesfully"}
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))



    
