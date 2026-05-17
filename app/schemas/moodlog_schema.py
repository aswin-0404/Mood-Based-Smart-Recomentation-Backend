from pydantic import BaseModel
from datetime import datetime


class CreateLog(BaseModel):
    mood_id : int

class LogResponse(BaseModel):
    id: int
    user_id: int
    mood_id: int
    logged_at: datetime

    class Config:
        from_attributes = True