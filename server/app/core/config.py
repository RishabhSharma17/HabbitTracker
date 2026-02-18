from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME:str = "FastApi Backend"
    DEBUG:bool = True
    DATABASE_URL:str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    model_config = {
        "env_file" : ".env"
    }


settings = Settings()