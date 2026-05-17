from fastapi import Request,HTTPException,Depends
from jose import JWTError,jwt
from sqlalchemy.orm import Session

from dotenv import load_dotenv
import os

from app.database import get_db
from app.models.user_model import User

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")

def get_current_user(request : Request ,db : Session=Depends(get_db)):
    
    token=request.cookies.get("access_token")

    if not token:
        raise HTTPException(status_code=401,detail="Not authenticated")
    
    try:
        payload=jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        email=payload.get("sub")

        if email is None:
            raise HTTPException(status_code=401,detail="Invalid token")
        
    except JWTError:
        raise HTTPException(status_code=401,detail="Invalid token")
    
    user=db.query(User).filter(
        User.email == email
    ).first()

    return user
        


