from fastapi import HTTPException,Response
from sqlalchemy.orm import Session

from app.models.user_model import User

from app.auth.hashing import hashpassword,verify_password

from app.auth.jwt_handler import create_accesstoken

def register_user(user,db : Session):
    try:

        user_exist=db.query(User).filter(
            User.email == user.email
        ).first()

        if user_exist:
            raise HTTPException(status_code=400,detail="Email already eexist")
        
        hashed_pass=hashpassword(user.password)

        new_user=User(
            username=user.username,
            email=user.email,
            password=hashed_pass
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return {"message":"user creatd successfully"}
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

def login_service(user,response :Response, db: Session):
    try:
        user_exist=db.query(User).filter(
            User.email == user.email
        ).first()

        if not user_exist :
            raise HTTPException(status_code=404,detail="User not found")
        
        if not verify_password(user.password,user_exist.password):
            raise HTTPException(status_code=401,detail="Invalid Password")
        
        access_token=create_accesstoken(data={"sub":user_exist.email})

        response.set_cookie(
            key="access_token",
            value=access_token,
            httponly=True,
            secure=False,
            samesite="lax"
        )

        return {"message":"Login successfull"}
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    
def logout_service(respose : Response):

    try:
        respose.delete_cookie(
            key="access_token"
        )
        return {"message": "logout succesfull"}
    except HTTPException as e:
        raise HTTPException(status_code=400,detail=str(e))


