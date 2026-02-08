# from aiogram.fsm.state import StatesGroup, State
# class RegisterState(StatesGroup):
#     language = State()
#     full_name = State()
#     phone_number = State()
#     location = State()
#
# class OrderState(StatesGroup):
#     choosing_product = State()
#     choosing_amount = State()
#     choosing_time = State()
#     confirming_order = State()

from aiogram.fsm.state import StatesGroup, State

class RegisterState(StatesGroup):
    full_name = State()
    phone_number = State()
    location = State()

class OrderState(StatesGroup):
    choosing_product = State()
    choosing_amount = State()
