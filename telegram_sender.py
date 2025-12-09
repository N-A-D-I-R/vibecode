import asyncio
from telegram import Bot

BOT_TOKEN = "ТОКЕН"
CHAT_ID = "ID"
TEXT_FILE = "message.txt"

async def send_message():
    with open(TEXT_FILE, "r", encoding="utf-8") as f:
        text = f.read()

    bot = Bot(token=BOT_TOKEN)
    await bot.send_message(chat_id=CHAT_ID, text=text)
    print("Сообщение отправлено!")

if __name__ == "__main__":
    asyncio.run(send_message())