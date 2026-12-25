from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Priority: real environment variable > .env file > default
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # Required, read from DATABASE_URL: postgresql+psycopg://user:password@host:port/db
    database_url: str
    app_env: str = "local"


settings = Settings()