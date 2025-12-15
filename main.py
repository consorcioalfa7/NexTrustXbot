import asyncio
import logging
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from bot.handlers import menu, shop
from bot.i18n import pt, fr, es, en  # manter assim

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = os.getenv("BOT_TOKEN")
DEFAULT_LANG = os.getenv("DEFAULT_LANG", "pt")

# Dicionário de idiomas
I18N = {
    "pt": pt.pt,
    "fr": fr.fr,
    "es": es.es,
    "en": en.en
}

dp = Dispatcher()

# Registrar routers
dp.include_router(menu.router)
dp.include_router(shop.router)

async def main():
    bot = Bot(token=BOT_TOKEN)
    logging.info("Bot iniciado...")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())
