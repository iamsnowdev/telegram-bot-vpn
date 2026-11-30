from pydantic import SecretStr, PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    # Model config
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    # Telegram
    bot_token: SecretStr
    admin_ids: list[int]
    support_username: str

    # Prices
    months_1: str = 199
    months_3: str = 529
    months_6: str = 999
    months_12: str = 1890

    # Database
    db_url: PostgresDsn

    # Remnawave
    remna_domain: str
    remna_token: str
    remna_prefix: str

    # Remnawave user standart values
    traffic_limit_bytes: int = 268_435_456_000
    hwid_device_limit: int = 5
    active_internal_squads: list[str]
    trial_duration: int = 7

    # Settings
    debug: bool = False


config = Config()