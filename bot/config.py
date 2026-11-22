from pydantic import SecretStr, PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    # Telegram
    bot_token: SecretStr
    admin_ids: list[int]
    support_username: str

    # Database
    db_url: PostgresDsn

    # Settings
    debug: bool = False

    # Model config
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


config = Config()