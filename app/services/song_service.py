from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.song_model  import Song
from app.models.mood_model import Mood

def create_song_service(song,current_user,db : Session):
    try:
        mood=db.query(Mood).filter(
            Mood.id == song.mood_id,
            Mood.user_id == current_user.id
        ).first()

        if not mood:
            raise HTTPException(status_code=404,detail="Mood not found")
        
        new_song=Song(
            title=song.title,
            artist=song.artist,
            energy_level=song.energy_level,
            tags=song.tags,
            mood_id=song.mood_id,
            user_id=current_user.id
        )

        db.add(new_song)
        db.commit()
        db.refresh(new_song)

        return new_song
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

def get_all_songs_service(current_user,db:Session, energy_level=None,tag=None,search=None):
    try:
        query=db.query(Song).filter(
            Song.user_id == current_user.id
        )

        if energy_level:
            query=query.filter(
                Song.energy_level == energy_level
            )

        if tag:
            query=query.filter(
                Song.tags.ilike(f"%{tag}%")
            )

        if search:
            query=query.filter(
                Song.title.ilike(f"%{search}%")
            )

        return query.all()
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    
def get_single_song_service(song_id,current_user,db: Session):
    try:
        song = db.query(Song).filter(
        Song.id == song_id,
        Song.user_id == current_user.id
        ).first()

        if not song:
            raise HTTPException(
                status_code=404,
                detail="Song not found"
            )

        return song
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))


def update_song_service(song_id,song_data,current_user,db:Session):
    try:
        song=db.query(Song).filter(
            Song.id==song_id,
            Song.user_id == current_user.id
        ).first()

        if not song:
            raise HTTPException(status_code=400,detail="Song not found")

        song.title=song_data.title
        song.artist = song_data.artist
        song.energy_level = song_data.energy_level
        song.tags = song_data.tags
        song.mood_id = song_data.mood_id

        db.commit()
        db.refresh(song)

        return song
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))
    

def delete_song_service(song_id,current_user,db : Session):
    try:
        song=db.query(Song).filter(
            Song.id==song_id,
            Song.user_id == current_user.id
        ).first()

        if not song:
            raise HTTPException(status_code=400,detail="Song not found")
        
        db.delete(song)
        db.commit()

        return {"message":"song deleted succesfully"}
    
    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))

    
