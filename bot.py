import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from openai import OpenAI, OpenAIError

# Environment variables
BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN not set")
if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY not set")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
client = OpenAI(api_key=OPENAI_API_KEY)

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("🤖 AI Bot ready! যেকোনো ভাষায় কথা বলো।")

@dp.message()
async def chat(message: types.Message):
    if not message.text:
        return
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Reply in the same language as the user."},
                {"role": "user", "content": message.text}
            ]
        )
        await message.answer(response.choices[0].message.content)
    except OpenAIError as e:
        print("OpenAI error:", e)
        await message.answer("❌ AI সমস্যা হচ্ছে, পরে আবার চেষ্টা করো।")
    except Exception as e:
        print("Unknown error:", e)

async def main():
    while True:
        try:
            await dp.start_polling(bot)
        except Exception as e:
            print("Bot crashed, restarting...", e)
            await asyncio.sleep(5)

if __name__ == "__main__":
    asyncio.run(main())
