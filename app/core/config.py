#конфиг
from typing import List
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    # Общие настройки
    APP_NAME: str = Field(default="llm-p", alias="APP_NAME")
    ENV: str = Field(default="local", alias="ENV")
    
    # JWT
    JWT_SECRET: str = Field(alias="JWT_SECRET")
    JWT_ALG: str = Field(default="HS256", alias="JWT_ALG")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=60, alias="ACCESS_TOKEN_EXPIRE_MINUTES")
    
    # бд (создается файл бд)
    SQLITE_PATH: str = Field(default="./app.db", alias="SQLITE_PATH")
    
    # OpenRouter из env файла
    OPENROUTER_API_KEY: str = Field(alias="OPENROUTER_API_KEY")
    OPENROUTER_BASE_URL: str = Field(default="https://openrouter.ai/api/v1", alias="OPENROUTER_BASE_URL")
    OPENROUTER_MODEL: str = Field(default="stepfun/step-3.5-flash:free", alias="OPENROUTER_MODEL")
    OPENROUTER_SITE_URL: str = Field(default="https://example.com", alias="OPENROUTER_SITE_URL")
    OPENROUTER_APP_NAME: str = Field(default="llm-fastapi-openrouter", alias="OPENROUTER_APP_NAME")
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = Field(default=[], alias="BACKEND_CORS_ORIGINS")
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# объявил настройку для переиспользования
settings = Settings()