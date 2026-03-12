from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    service_name: str = "ia-dedicada"
    service_api_key: str = ""

    llm_model: str = "Qwen/Qwen2.5-7B-Instruct"
    llm_temperature: float = 0.2
    llm_timeout_seconds: int = 60

    ollama_base_url: str | None = None
    ollama_model: str = "qwen2.5:7b-instruct"

    rag_top_k_default: int = 6
    rag_max_top_k: int = 20


settings = Settings()
