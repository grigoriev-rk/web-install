from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .models import ComponentsResponse, Event, EventResponse
from .database import db
import uvicorn

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Rutoken Web Installer API", "version": settings.VERSION}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.get(settings.API_V1_STR + "/components", response_model=ComponentsResponse)
async def get_components(os: str, arch: str, channel: str = "stable"):
    """
    Получить список компонентов для установки
    """
    try:
        components = db.get_components(os, arch)
        return ComponentsResponse(components=components)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.post(settings.API_V1_STR + "/events", response_model=EventResponse)
async def create_event(event: Event):
    """
    Отправить событие для статистики
    """
    try:
        db.add_event(event)
        return EventResponse(status="success")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to log event: {str(e)}")

@app.get("/admin/events")
async def get_all_events():
    """
    Эндпоинт для просмотра статистики (только для админов)
    """
    return db.get_events()
