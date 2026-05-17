from fastapi import HTTPException,Depends,APIRouter
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.auth.oauth2 import get_current_user

from app.services.moodlog_service import create_log_service,get_all_logs_service,get_recent_log_service,delete_log_service
from app.schemas.moodlog_schema import CreateLog,LogResponse

router=APIRouter(prefix='/moodlog',tags=["Mood Logs"])

@router.post('/create-log')
def create_log(moodlog_data : CreateLog,current_user=Depends(get_current_user),db:Session=Depends(get_db)):
    try:
        return create_log_service(moodlog_data,current_user,db)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

@router.get('/get-all-logs')
def get_all_logs(current_user =Depends(get_current_user),db:Session=Depends(get_db)):
    try:
        return get_all_logs_service(current_user,db)
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    
@router.get('/get-recent-logs')
def get_recent_logs(current_user =Depends(get_current_user),db:Session=Depends(get_db)):
    try:
        return get_recent_log_service(current_user,db)
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    
@router.delete('/delete-log/{moodlog_id}')
def delete_log(moodlog_id: int, current_user=Depends(get_current_user),db:Session=Depends(get_db)):
    try:
        return delete_log_service(moodlog_id,current_user,db)
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
