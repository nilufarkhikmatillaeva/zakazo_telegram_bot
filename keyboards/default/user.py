from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

# Keyboard for normal users
user_menu_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📋 Bugungi menyu")],
        [KeyboardButton(text="🛒 Buyurtma berish"), KeyboardButton(text="❌ Buyurtmani bekor qilish")]
    ],
    resize_keyboard=True
)
