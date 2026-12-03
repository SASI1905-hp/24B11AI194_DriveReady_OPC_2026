from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Invoice Supplier Reconciliation"
    database_url: str = "sqlite:///./data/reconciliation.db"
    groq_api_key: str | None = None
    groq_model: str = "llama-3.3-70b-versatile"
    cors_origins: str = "http://localhost:5173"
    upload_dir: str = "./data/uploads"
    knowledge_base_dir: str = "./knowledge_base"
    price_tolerance_percent: float = 0
    quantity_tolerance: float = 0
    auto_approval_enabled: bool = False
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def allowed_origins(self):
        return [x.strip() for x in self.cors_origins.split(",") if x.strip()]

settings = Settings()
