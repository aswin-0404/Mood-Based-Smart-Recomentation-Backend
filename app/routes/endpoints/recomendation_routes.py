from fastapi import HTTPException,APIRouter,Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth.oauth2 import get_current_user

from app.services.recomendation_service import get_recomentation_service

router=APIRouter(prefix='/recomentations',tags=['Rrecomentation'])

@router.get('/recomented-songs')
def get_recomented_songs(current_user=Depends(get_current_user),db:Session=Depends(get_db)):
    try:
        return get_recomentation_service(current_user,db)
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))