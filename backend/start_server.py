#!/usr/bin/env python3
"""
Скрипт для запуска backend сервера
"""
import uvicorn
from app.main import app
from app.config import settings

if __name__ == "__main__":
    print(f"Запуск сервера Rutoken Web Installer API...")
    print(f"Документация: http://{settings.HOST}:{settings.PORT}/docs")
    print(f"API: http://{settings.HOST}:{settings.PORT}/v1/components")

    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.RELOAD,
        log_level="info"
    )