from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = Field(default="postgresql+psycopg://tourista:tourista@localhost:5432/tourista")
    jwt_secret_key: str = Field(default="change_me")
    jwt_algorithm: str = Field(default="HS256")
    jwt_expire_minutes: int = Field(default=480)

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
