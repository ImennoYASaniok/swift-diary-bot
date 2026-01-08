from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from keyboards.keyboards_general_menu import reply_general_menu
from handlers.handlers_general_menu import send_message_general_menu

next_button_router = Router()

@next_button_router.message(F.text == str(reply_general_menu.get_button_next_text()))
async def handle_next_button(message: Message, state: FSMContext):
    curr_state = await state.get_state()
    if curr_state == reply_general_menu.get_state():
        reply_general_menu.update_ind()
        await send_message_general_menu(message)