from fastapi import FastAPI
from app.database import Base,engine
from fastapi.middleware.cors import CORSMiddleware

from  app.routes.routers import api_router


app=FastAPI()

app.add_middleware(
    CORSMiddleware,

    allow_origins=[
    "http://127.0.0.1:5173",
],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(api_router)

@app.get("/")
def root():
    return {"message":"Mood Recommendation API Running"}