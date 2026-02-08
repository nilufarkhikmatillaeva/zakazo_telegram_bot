from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from states.user import RegisterState
from core.db_settings import execute_query
from keyboards.default.user import user_menu_keyboard  # ✅ import keyboard

router = Router()

@router.message(F.text == "/start")
async def start_handler(message: types.Message, state: FSMContext):
    # Check if user already exists
    user = execute_query("SELECT * FROM users WHERE telegram_id=%s", (message.from_user.id,), fetch="one")
    if user:
        await message.answer(
            "Siz ro'yxatdan o'tgansiz! Menyudan buyurtma berishingiz mumkin.",
            reply_markup=user_menu_keyboard
        )
        return

    await message.answer("Salom! Avvalo, ro'yxatdan o'ting.\nIsmingizni kiriting:")
    await state.set_state(RegisterState.full_name)


@router.message(RegisterState.full_name)
async def get_name(message: types.Message, state: FSMContext):
    await state.update_data(full_name=message.text)
    await message.answer("Telefon raqamingizni kiriting:")
    await state.set_state(RegisterState.phone_number)


@router.message(RegisterState.phone_number)
async def get_phone(message: types.Message, state: FSMContext):
    await state.update_data(phone_number=message.text)
    await message.answer("Yashash joyingizni kiriting:")
    await state.set_state(RegisterState.location)


@router.message(RegisterState.location)
async def get_location(message: types.Message, state: FSMContext):
    data = await state.get_data()

    execute_query(
        "INSERT INTO users (telegram_id, full_name, username) VALUES (%s,%s,%s)",
        (message.from_user.id, data['full_name'], message.from_user.username)
    )
    await state.clear()
    await message.answer(
        "Ro'yxatdan muvaffaqiyatli o'tdingiz! Endi buyurtma berishingiz mumkin.",
        reply_markup=user_menu_keyboard
    )
