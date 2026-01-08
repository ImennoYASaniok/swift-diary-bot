from aiogram import F, Router
from aiogram.filters import CommandStart, Command, or_f
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from keyboards.keyboards_general_menu import reply_general_menu
from utils.util_text_message import get_text_message
from bot_session import bot
from bot_session import Form_Session

general_menu_router = Router()

async def send_message_general_menu(message: Message):
    await message.answer(
        get_text_message("start").format(message.from_user.first_name),
        reply_markup=reply_general_menu.get_markup()
    )

@general_menu_router.message(or_f(CommandStart(), F.text == str(reply_general_menu.get_button_text("default_1"))))
async def handle_general_menu(message: Message, state: FSMContext):
    await state.set_state(Form_Session.GENERAL_MENU)
    await send_message_general_menu(message)

# @general_menu_router.message(F.text.in_(reply_general_menu.get_all_button_texts("choose")))
# async def handle_general_menu(message: Message, state: FSMContext):
#     reply_general_menu.change_button_value("choose")
#     await state.set_state(Form_Session.GENERAL_MENU)
#     await message.answer(
#         get_text_message("temp").format(reply_general_menu.get_button_value("choose")),
#         reply_markup = reply_general_menu.get_markup()
#     )