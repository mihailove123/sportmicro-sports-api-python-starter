from functools import lru_cache

try:
    from pydantic import AnyUrl, Field
    from pydantic_settings import BaseSettings, SettingsConfigDict
except ImportError:  # pragma: no cover - fallback for standard-library-only validation runs
    class AnyUrl(str):
        pass

    def Field(*, default=None, alias=None, min_length=None, gt=None):
        return default

    class BaseSettings:
        def __init__(self, **data):
            defaults = {
                "sportmicro_api_key": data.get("SPORTMICRO_API_KEY", ""),
                "sportmicro_base_url": data.get("SPORTMICRO_BASE_URL", "https://football.sportmicro.com"),
                "sportmicro_timeout_seconds": data.get("SPORTMICRO_TIMEOUT_SECONDS", 10.0),
            }
            for key, value in defaults.items():
                setattr(self, key, value)

    class SettingsConfigDict(dict):
        pass


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    sportmicro_api_key: str = Field(default="", alias="SPORTMICRO_API_KEY", min_length=1)
    sportmicro_base_url: AnyUrl = Field(default="https://football.sportmicro.com", alias="SPORTMICRO_BASE_URL")
    sportmicro_timeout_seconds: float = Field(default=10.0, alias="SPORTMICRO_TIMEOUT_SECONDS", gt=0)

    def __init__(self, **data):
        super().__init__(**data)
        self.sportmicro_api_key = data.get("SPORTMICRO_API_KEY", getattr(self, "sportmicro_api_key", ""))
        self.sportmicro_base_url = data.get("SPORTMICRO_BASE_URL", getattr(self, "sportmicro_base_url", "https://football.sportmicro.com"))
        self.sportmicro_timeout_seconds = data.get("SPORTMICRO_TIMEOUT_SECONDS", getattr(self, "sportmicro_timeout_seconds", 10.0))


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
