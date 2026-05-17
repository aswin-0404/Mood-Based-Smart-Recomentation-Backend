from fastapi import APIRouter

from app.routes.endpoints.auth_routes import router as auth_route
from app.routes.endpoints.mood_routes import router as mood_route
from app.routes.endpoints.song_routes import router as song_route
from app.routes.endpoints.moodlog_routes import router as moodlog_route
from app.routes.endpoints.recomendation_routes import router as recomentation_route
from app.routes.endpoints.anlytics_routes import router as analytics_route

api_router=APIRouter()

api_router.include_router(auth_route)
api_router.include_router(mood_route)
api_router.include_router(song_route)
api_router.include_router(moodlog_route)
api_router.include_router(recomentation_route)
api_router.include_router(analytics_route)

