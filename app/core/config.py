
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "Team-Collaboation & Task-MGT"
    ENV: str = "Development"
    HOST: str = "0.0.0.0"
    PORT: str = "8000"

    ALLOWED_HOSTS : list[str] = ["*"]
    API_VERSION_STR: str = "/api/v1"
    
    DATABASE_URL: str = ""
    model_config = SettingsConfigDict(env_file=".env", extra='ignore')


settings = Settings()