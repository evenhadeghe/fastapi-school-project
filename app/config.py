from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    app_name: str = "FastAPI School Project"
    database_url: str = "sqlite:///./school.db"
    secret_key: str = "super-secret-key-change-me"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 45

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
