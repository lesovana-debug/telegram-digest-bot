import asyncio
import logging
from datetime import datetime, timedelta
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from app.config import config
from app.db.base import async_session, init_db
from app.db.chat_repositories import ChatMessageRepository
from app.utils.summarize import generate_daily_digest
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Инициализация бота
bot = Bot(token=config.BOT_TOKEN)
dp = Dispatcher()
scheduler = AsyncIOScheduler()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Я бот для дайджеста чата. Добавь меня в группу, и я начну собирать сообщения.")

@dp.message(Command("digest"))
async def cmd_digest(message: types.Message):
    async with async_session() as session:
        repo = ChatMessageRepository(session)
        messages = await repo.get_messages_since(
            chat_id=message.chat.id,
            since=datetime.utcnow() - timedelta(days=1)
        )
        summary = generate_daily_digest(messages, [])
        await message.answer(summary)

@dp.message()
async def save_message(message: types.Message):
    if not message.text and not message.caption:
        return
    
    async with async_session() as session:
        repo = ChatMessageRepository(session)
        await repo.create({
            "message_id": message.message_id,
            "chat_id": message.chat.id,
            "from_user_id": message.from_user.id,
            "text": message.text or message.caption or "",
            "message_type": "text",
            "created_at": datetime.utcnow()
        })
        await session.commit()
    logger.info(f"Сообщение сохранено: {message.text or message.caption}")

async def send_daily_digest(chat_id: int):
    async with async_session() as session:
        repo = ChatMessageRepository(session)
        messages = await repo.get_messages_since(
            chat_id=chat_id,
            since=datetime.utcnow() - timedelta(days=1)
        )
        summary = generate_daily_digest(messages, [])
        await bot.send_message(chat_id, summary)

async def main():
    # Инициализация базы данных
    await init_db()
    
    # Настройка ежедневного дайджеста в 19:00
    scheduler.add_job(
        send_daily_digest,
        CronTrigger(hour=17, minute=0),  # 19:00 по Берлину (UTC+2)
        args=[YOUR_CHAT_ID],  # Замените на ID вашего чата
        timezone=config.DEFAULT_TIMEZONE
    )
    scheduler.start()
    
    # Запуск бота
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())