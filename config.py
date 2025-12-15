# bot/config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    BOT_TOKEN: str = os.getenv("BOT_TOKEN")
    OWNER_ID: int = int(os.getenv("OWNER_ID", "0"))
    ADMIN_ID: int = int(os.getenv("ADMIN_ID", "0"))

    # Banco de dados (ajustado aos nomes do seu .env)
    DB_HOST: str = os.getenv("POSTGRES_HOST", "db")
    DB_PORT: int = int(os.getenv("POSTGRES_PORT", 5432))
    DB_NAME: str = os.getenv("POSTGRES_DB", "nextrustx_shop")
    DB_USER: str = os.getenv("POSTGRES_USER", "nextrustx_user")
    DB_PASSWORD: str = os.getenv("POSTGRES_PASSWORD", "changeme")

    # Redis
    REDIS_HOST: str = os.getenv("REDIS_HOST", "redis")
    REDIS_PORT: int = int(os.getenv("REDIS_PORT", 6379))

    DEFAULT_LANG: str = os.getenv("DEFAULT_LANG", "pt")

settings = Settings()
