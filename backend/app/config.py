from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "kyc_verification"
    postgres_user: str = "postgres"
    postgres_password: str = "postgres"
    
    mongodb_uri: str = "mongodb://localhost:27017"
    
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()

