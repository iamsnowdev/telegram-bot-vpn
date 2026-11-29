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
    months_1: str
    months_3: str
    months_6: str
    months_12: str

    # Database
    db_url: PostgresDsn

    # Remnawave
    remna_domain: str
    remna_token: str

    # Settings
    debug: bool = False


config = Config()