import asyncio
import logging
from aiogram import Bot, Dispatcher
from core.config import BOT_TOKEN, DEVELOPER_ID
from handlers import include_routers
from utils.queries import create_tables

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

async def startup(bot: Bot):
    await create_tables()
    await bot.send_message(chat_id=DEVELOPER_ID, text="Bot started ✅")

async def shutdown(bot: Bot):
    await bot.send_message(chat_id=DEVELOPER_ID, text="Bot stopped ❌")

async def main():
    main_router = include_routers()
    dp.include_router(main_router)

    dp.startup.register(startup)
    dp.shutdown.register(shutdown)

    await dp.start_polling(bot, polling_timeout=5)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
