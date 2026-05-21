from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Fractal Leaf API"

    DATABASE_URL: str

    AWS_REGION: str | None = None
    AWS_SECRET_NAME: str | None = None

    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 30

    MAX_LOGIN_ATTEMPTS: int = 5
    LOCKOUT_MINUTES: int = 15

    class Config:
        env_file = ".env"

settings = Settings()