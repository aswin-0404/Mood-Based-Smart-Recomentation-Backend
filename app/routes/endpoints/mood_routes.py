from fastapi import Depends,HTTPException,APIRouter
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.mood_schema import CreateMood,UpdateMood

from app.services.mood_service import create_mood_service,get_all_mood_service,get_single_mood_service,update_mood_service,delete_mood_service
from app.auth.oauth2 import get_current_user

router=APIRouter(prefix='/mood',tags=['Mood'])

@router.post('/create-mood')
def create_mood(data : CreateMood,db : Session=Depends(get_db), current_user=Depends(get_current_user)):
    try:
        return create_mood_service(data,db,current_user)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

@router.get('/get-all-moods')
def get_all_moods(current_user=Depends(get_current_user),db : Session=Depends(get_db)):
    try:
        return get_all_mood_service(current_user,db)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

@router.get('/get-single-mood/{mood_id}')
def get_single_mood(mood_id : int ,current_user=Depends(get_current_user),db:Session=Depends(get_db)):
    try:
        return get_single_mood_service(mood_id,current_user,db)
    

    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))


@router.put('/update-mood/{mood_id}')
def update_mood(mood_data : UpdateMood, mood_id : int, current_user=Depends(get_current_user),db:Session=Depends(get_db)):
    try:
        return update_mood_service(mood_data,mood_id,current_user,db)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

@router.delete('/delete-mood/{mood_id}')
def delete_mood(mood_id : int, current_user=Depends(get_current_user),db:Session=Depends(get_db)):
    try:
        return delete_mood_service(mood_id,current_user,db)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))