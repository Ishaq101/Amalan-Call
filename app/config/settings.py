"""
Configuration settings for Amal Muslim Reminder Bot
"""
from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    # Telegram Bot Configuration
    TELEGRAM_BOT_TOKEN: str = ""
    
    # Database Configuration
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/amal_bot"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Application Settings
    APP_NAME: str = "Amal Muslim Reminder Bot"
    DEBUG: bool = True
    TIMEZONE: str = "Asia/Jakarta"
    
    # ICS Calendar Settings
    ICS_TOKEN_LENGTH: int = 32
    ICS_EXPIRY_DAYS: int = 365
    
    # API Settings
    API_V1_PREFIX: str = "/api/v1"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
