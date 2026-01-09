import asyncio
from aiogram import Bot, Dispatcher, types
from openai import OpenAI
import os

BOT_TOKEN = os.environ.get("BOT_TOKEN")
OPENAI_KEY = os.environ.get("OPENAI_API_KEY")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
client = OpenAI(api_key=OPENAI_KEY)

@dp.message(commands=["start"])
async def start(message: types.Message):
    await message.answer("🤖 AI Bot ready! যেকোনো ভাষায় কথা বলো।")

@dp.message()
async def ai_chat(message: types.Message):
    if not message.text:
        return

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Reply in the same language as the user."},
            {"role": "user", "content": message.text}
        ]
    )

    await message.answer(response.choices[0].message.content)

async def main():
    await dp.start_polling(bot)

asyncio.run(main())
