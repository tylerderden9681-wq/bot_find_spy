import asyncio
import os
import logging
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from handlers import router

load_dotenv()

bot_token = os.getenv('BOT_TOKEN')
channel_id = os.getenv('CHANNEL_ID')
log_format = os.getenv('LOG_FORMAT')

logging.basicConfig(
    level=logging.INFO,
    format=log_format
)

logger = logging.getLogger(__name__)


bot = Bot(token=bot_token)
dp = Dispatcher()

CHANNEL_ID = channel_id
    

# Основной цикл запуска бота
async def main():
    logging.info('Бот запущен')
    dp.include_router(router)
    logging.info('Роутер подключен')
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())