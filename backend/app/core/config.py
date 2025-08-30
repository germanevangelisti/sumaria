from typing import List
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # API Configuration
    DEBUG: bool = False
    SECRET_KEY: str
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000"]
    
    # Database
    DATABASE_URL: str
    
    # JWT
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # External Services
    JUDICIAL_SYSTEM_API_URL: str
    JUDICIAL_SYSTEM_API_KEY: str
    
    class Config:
        env_file = ".env"

settings = Settings()
