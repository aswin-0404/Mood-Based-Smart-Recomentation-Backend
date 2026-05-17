from fastapi import APIRouter,Depends,HTTPException,Query
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db

from app.auth.oauth2 import get_current_user

from app.services.song_service import create_song_service,get_all_songs_service,update_song_service,delete_song_service,get_single_song_service
from app.schemas.song_schema import CreateSong,SongUpdate,SongResponse

router=APIRouter(prefix='/song',tags=['Songs'])

@router.post('/create-song',response_model=SongResponse)
def create_song(song: CreateSong,current_user=Depends(get_current_user),db : Session=Depends(get_db)):
    try:
        return create_song_service(song,current_user,db)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    
@router.get('/get-songs',response_model=List[SongResponse])
def get_songs(energy_level : int |None =Query(None),tag :str |None=Query(None),search : str | None =Query(None),current_user=Depends(get_current_user),db : Session=Depends(get_db)):
    try:
        return get_all_songs_service(current_user,db,energy_level,tag,search)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

@router.get('/single-song/{song_id}',response_model=SongResponse)
def get_song(song_id : int , current_user=Depends(get_current_user),db:Session=Depends(get_db)):
    try:
        return get_single_song_service(song_id,current_user,db)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    
@router.put('/update-song/{song_id}',response_model=SongResponse)
def update_song(song_id : int ,song_data : SongUpdate ,current_user =Depends(get_current_user),db : Session=Depends(get_db)):
    try:
        return update_song_service(song_id,song_data,current_user,db)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    
@router.delete('/delete-song/{song_id}')
def delete_song(song_id : int , current_user=Depends(get_current_user),db : Session=Depends(get_db)):
    try:
        return delete_song_service(song_id,current_user,db)
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))



