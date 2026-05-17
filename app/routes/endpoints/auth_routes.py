from fastapi import APIRouter,Depends,HTTPException,Response
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.user_schema import UserCreate,UserLogin

from app.auth.oauth2 import get_current_user

from app.services.auth_service import register_user,login_service,logout_service

router=APIRouter(prefix='/auth',tags=['Authentication'])

@router.post('/register')
def register(user : UserCreate,db : Session=Depends(get_db)):
    try:
        return register_user(user,db)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    
@router.post('/login')
def login(user : UserLogin,response : Response,db : Session=Depends(get_db)):
    try:
        return login_service(user,response,db)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))

@router.post('/logout')
def logout(response: Response):
    try:
        return logout_service(response)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))


@router.get("/me")
def get_me(current_user=Depends(get_current_user)):


    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email
    }