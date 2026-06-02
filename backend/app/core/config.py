from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Jeevantara ERP Backend"
    env: str = "dev"
    database_url: str = "sqlite+pysqlite:///:memory:"
    secret_key: str = "dev-secret"
    access_token_expire_minutes: int = 480


settings = Settings()
