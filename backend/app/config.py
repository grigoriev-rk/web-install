import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # API settings
    API_V1_STR: str = "/v1"
    PROJECT_NAME: str = "Rutoken Web Installer API"
    VERSION: str = "1.0.0"

    # Server settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    RELOAD: bool = True

    # CORS settings
    BACKEND_CORS_ORIGINS: list = ["*"]

    class Config:
        case_sensitive = True


settings = Settings()