from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://attribution:attribution_pass@localhost:5434/attribution_review"
    PROJECT_NAME: str = "广告归因异常复核 API"
    VERSION: str = "0.1.0"
    DEBUG: bool = True

    class Config:
        env_file = ".env"


settings = Settings()
