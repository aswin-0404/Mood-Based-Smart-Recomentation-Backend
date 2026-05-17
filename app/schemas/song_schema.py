from pydantic import BaseModel

class CreateSong(BaseModel):

    title : str
    artist : str
    energy_level : int | None=None
    tags : str | None=None
    mood_id : int


class SongUpdate(BaseModel):
    title : str
    artist : str
    energy_level : int | None=None
    tags : str | None=None
    mood_id : int

class SongResponse(BaseModel):

    id: int
    title: str
    artist: str
    energy_level: int | None
    tags: str | None
    mood_id: int
    user_id: int

    class Config:
        from_attributes = True