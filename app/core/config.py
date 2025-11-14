from pydantic import BaseSettings, PostgresDsn, Field


class Settings(BaseSettings):
    PROJECT_NAME: str = "my-fastapi-project-scaffold"
    DEBUG: bool = False
    DATABASE_URL: PostgresDsn
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    JWT_SECRET: str = Field(..., env="JWT_SECRET")
    JWT_ALGORITHM: str = "HS256"

    class Config:
        env_file = ".env"


settings = Settings()
