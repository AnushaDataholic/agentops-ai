from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    openai_api_key: SecretStr
    openai_model: str = "gpt-4.1-mini"

    max_agent_iterations: int = Field(default=3, ge=1)
    max_tool_calls: int = Field(default=15, ge=3)
    execution_timeout_seconds: int = Field(default=120, ge=1)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()