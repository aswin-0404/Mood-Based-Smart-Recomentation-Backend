from pydantic import BaseModel

class CreateMood(BaseModel):
    name : str
    description : str | None=None

class UpdateMood(BaseModel):
    name : str
    description : str | None=None

class MoodResponse(BaseModel):
    id : int
    name : str
    description : str | None
    user_id : int

    class Config:
        from_attributes=True
        
