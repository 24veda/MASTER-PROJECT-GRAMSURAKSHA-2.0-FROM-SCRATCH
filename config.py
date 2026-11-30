from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    app_env: str = "development"
    secret_key: str = "INSECURE-DEV-ONLY-change-me"
    database_url: str = "sqlite:///./grams_suraksha.db"
    cors_origins: str = "http://localhost:5173"
    bootstrap_admin_email: str = ""
    bootstrap_admin_password: str = ""
    session_ttl_hours: int = 12
    device_stale_seconds: int = 180

    @property
    def origins(self):
        return [x.strip() for x in self.cors_origins.split(",") if x.strip()]

settings = Settings()
