from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parents[3]
ENV_FILE = BASE_DIR / "12_config" / ".env"

if ENV_FILE.exists():
    load_dotenv(ENV_FILE)
else:
    example_file = BASE_DIR / "12_config" / ".env.example"
    if example_file.exists():
        load_dotenv(example_file)


@dataclass(frozen=True)
class AppConfig:
    app_env: str
    app_name: str
    db_host: str
    db_port: int
    db_name: str
    db_user: str
    db_password: str

    @property
    def db_conninfo(self) -> str:
        return (
            f"host={self.db_host} "
            f"port={self.db_port} "
            f"dbname={self.db_name} "
            f"user={self.db_user} "
            f"password={self.db_password}"
        )


def get_config() -> AppConfig:
    return AppConfig(
        app_env=os.getenv("APP_ENV", "development"),
        app_name=os.getenv("APP_NAME", "Sistema Forestal PostgreSQL"),
        db_host=os.getenv("DB_HOST", "localhost"),
        db_port=int(os.getenv("DB_PORT", "5432")),
        db_name=os.getenv("DB_NAME", "sistema_forestal"),
        db_user=os.getenv("DB_USER", "postgres"),
        db_password=os.getenv("DB_PASSWORD", "postgres"),
    )