from fastapi import APIRouter,HTTPException,Depends
from sqlalchemy.orm import Session

from app.auth.oauth2 import get_current_user
from app.database import get_db
from app.services.analytics_service import get_trends_service,get_log_activity_service

router=APIRouter(prefix='/analytics',tags=['Analytics'])

@router.get('/get-trends')
def get_trends(current_user=Depends(get_current_user),db:Session=Depends(get_db)):
    try:
        return get_trends_service(current_user,db)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    
    
@router.get('/log-activity')
def log_activity(current_user=Depends(get_current_user),db:Session=Depends(get_db)):
    try:
        return get_log_activity_service(current_user,db)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))