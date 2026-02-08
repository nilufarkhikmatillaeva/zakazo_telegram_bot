from aiogram import Router, F, types
from core.db_settings import execute_query

router = Router()

@router.message(F.text == "📋 Bugungi menyu")
async def show_menu(message: types.Message):
    menu = execute_query("""
        SELECT p.title, p.price, mp.amount
        FROM menu_products mp
        JOIN products p ON p.id = mp.product_id
        WHERE mp.date_of_menu = CURRENT_DATE
    """, fetch="all")

    if not menu:
        await message.answer("Bugungi menyu mavjud emas.")
        return

    text = "Bugungi menyu:\n"
    for item in menu:
        text += f"{item[0]} - {item[1]} so'm ({item[2]} dona)\n"
    await message.answer(text)

@router.message(F.text == "🛒 Buyurtma berish")
async def make_order(message: types.Message):
    await message.answer("Buyurtma qabul qilindi ✅")

@router.message(F.text == "❌ Buyurtmani bekor qilish")
async def cancel_order(message: types.Message):
    await message.answer("Buyurtma bekor qilindi ✅")
