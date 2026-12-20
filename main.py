import asyncio
import logging

from aiogram import Bot, Dispatcher

import config
from bot.handlers import start, links
from bot.db.database import init_db


async def main():
	logging.basicConfig(level=logging.INFO)

	bot = Bot(token=config.TELEGRAM_BOT_TOKEN)
	dp = Dispatcher()
	dp.include_router(start.router)
	dp.include_router(links.router)

	logging.info("Бот запущен")
	await init_db()
	await dp.start_polling(bot)


if __name__ == "__main__":
	asyncio.run(main())
