import asyncio
import logging
import os
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command, CommandStart
from dotenv import load_dotenv

# Загружаем переменные из .env файла
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("Токен не найден! Проверьте файл .env")

# Включаем логирование, чтобы видеть ошибки в консоли сервера
logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "/save делай и спина болеть не будет\n"
        "в остальном сам разберешься, не дегройд"
        "наверное"
    )

@dp.message(Command("save"))
async def save_video(message: Message):
    if not message.reply_to_message:
        await message.reply("Reply = контент")
        return

    user_id = message.from_user.id
    target_message = message.reply_to_message

    if not (target_message.video or target_message.video_note):
        await message.reply("Это не видеосообщение, ты неадекватный?")
        return

    try:
        await bot.copy_message(
            chat_id=user_id,
            from_chat_id=message.chat.id,
            message_id=target_message.message_id
        )
        await message.reply("Все файн")
    except Exception as e:
        logging.error(f"Ошибка сохранения: {e}")
        await message.reply(
            "дЭбил??\n"
            "/start в ЛС со мной нажми, "
        )

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())