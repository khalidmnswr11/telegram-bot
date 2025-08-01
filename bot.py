import os
import requests
from aiogram import Bot, Dispatcher, executor, types

TOKEN = os.getenv("BOT_TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler()
async def reply(message: types.Message):
    text = message.text.lower()

    if "السلام" in text:
        await message.reply("وعليكم السلام 🌹")
    elif "احبك" in text:
        await message.reply("وأنا بعد أحبك ❤️")
    elif "شخبارك" in text:
        await message.reply("بخير دامك بخير 🤍")
    elif "وش قبيلتك" in text:
        await message.reply("أنا من سحابة الذكاء الصناعي ☁️🤖")
    elif "tiktok.com" in text or "vm.tiktok.com" in text:
        await download_tiktok(message, text)
    else:
        await message.reply("أنا بوت ذكي وأرد عليك + أحمّل مقاطع تيك توك بدون علامة مائية 😉")

async def download_tiktok(message, url):
    await message.reply("جاري التحميل بدون علامة مائية...")

    try:
        api = "https://api.tiklydown.me/api/download?url=" + url
        res = requests.get(api).json()
        video = res["video"]["no_watermark"]
        await bot.send_video(message.chat.id, video)
    except:
        await message.reply("ما قدرت أحمّل المقطع. تأكد من الرابط.")

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)
