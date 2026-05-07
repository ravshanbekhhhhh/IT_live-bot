from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="🏫IT Live o'quv markazi haqida")],
    [KeyboardButton(text="📚Kurslar"),KeyboardButton(text="👨‍🏫Mentorlar")],
    [KeyboardButton(text="📞Nomer qoldirish",request_contact=True),KeyboardButton(text="📍Lokatsiyamiz")]
],resize_keyboard=True)


kurslar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="🤖IT Kids"),KeyboardButton(text="🧑‍💻Foundation")],
    [KeyboardButton(text="🌐Frontend"),KeyboardButton(text="📊Backend")],
    [KeyboardButton(text="🧮Buxgalteriya"),KeyboardButton(text="⚠️Kiberxavfsizlik")],
    [KeyboardButton(text="🔙Orqaga")]
],resize_keyboard=True)