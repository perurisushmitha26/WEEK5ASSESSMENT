
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    DATABASE_URL: str = "postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/chat_app"

    API_KEYS: str = "my_chat_app_secret_123"

    GEMINI_API_KEY: str = ""

    HISTORY_WINDOW_MESSAGES: int = 20

    RATE_LIMIT_PER_MINUTE: int = 10

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
def get_settings():
    return settings


