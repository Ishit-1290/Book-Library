from  pydantic_settings import BaseSettings
#import the dotenv package to load environment variables from a .env file
from dotenv import load_dotenv
abc = load_dotenv('.env')


class Settings(BaseSettings):
    PROJECT_NAME: str = "My FastAPI Project"
    PROJECT_VERSION: str = "1.0.0"
    DATABASE_URL: str = abc.get('DATABASE_URL', 'sqlite:///./test.db')
    SECRET_KEY: str = abc.get('SECRET_KEY', 'your-secret-key')
    ACCESS_TOKEN_EXPIRE_MINUTES: int = abc.get('ACCESS_TOKEN_EXPIRE_MINUTES', 30)

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()