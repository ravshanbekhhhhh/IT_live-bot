import asyncio
from os import getenv
from dotenv import load_dotenv
from aiogram import Bot,Dispatcher,F
from aiogram.filters import Command
from aiogram.types import Message
from buttons import menu,kurslar
load_dotenv()

TOKEN=getenv("BOT_TOKEN")

dp=Dispatcher()

@dp.message(Command("start"))
async def command_start(msg:Message):
    await msg.answer(f"Assalomu aleykum {msg.from_user.full_name} IT live info botiga hush kelibsiz!!!",reply_markup=menu)

@dp.message(F.text=="🏫IT Live o'quv markazi haqida")
async def info(msg:Message):
    await msg.answer("""Biz haqimizda
IT LIVE ACADEMY - 08.09.2022 yil tashkil etilgan va hozirgacha faoliyat olib kelmoqda. 
IT LIVE ACADEMY kompaniyasining asosiy faoliyat turi ikkiga bo'linadi, -Kelajak kasblariga o'qitish -IT sohasida xizmatlarini yetkazib berish dan iborat. 
Bizning akademiyamiz axborot texnologiyalarining barcha tendensiyalari bilan yaqindan tanishtiradi. 
Shinam o‘quv binosi va zamonaviy texnologiyalarga asoslangan kurslar dasturi bilan yurtimizning eng yirik, xalqaro kompaniyalarida IT karyerangizni boshlaysiz.""")


@dp.message(F.text=="📚Kurslar")
async def courses(msg:Message):
    await msg.answer("Bizning kurslar",reply_markup=kurslar)


@dp.message(F.text=="🔙Orqaga")
async def back(msg:Message):
    await msg.answer("Bosh menyu",reply_markup=menu)


@dp.message(F.text=="📍Lokatsiyamiz")
async def location(msg:Message):
    await msg.answer("Bizning lokatsiyamiz")
    await msg.answer_location(40.4974700090313, 68.76732971288472)

async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())