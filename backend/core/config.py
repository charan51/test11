# Core Configuration
import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Test Application"
    debug: bool = True
    database_url: str = "postgresql://localhost/testdb"
    
    class Config:
        env_file = ".env"

settings = Settings()
