import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from handlers import router

load_dotenv()

bot_token = os.getenv('BOT_TOKEN')
channel_id = os.getenv('CHANNEL_ID')

bot = Bot(token=bot_token)
dp = Dispatcher()

CHANNEL_ID = channel_id
    

# Основной цикл запуска бота
async def main():
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())