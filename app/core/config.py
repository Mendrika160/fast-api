import os
from dataclasses import dataclass

try:
    from dotenv import load_dotenv
except Exception:  # pragma: no cover - optional dependency
    load_dotenv = None


@dataclass(frozen=True)
class Settings:
    database_url: str
    api_key: str


def _load_env() -> None:
    if load_dotenv:
        load_dotenv()


def get_settings() -> Settings:
    _load_env()
    return Settings(
        database_url=os.getenv("DATABASE_URL", "").strip(),
        api_key=os.getenv("API_KEY", "").strip(),
    )
