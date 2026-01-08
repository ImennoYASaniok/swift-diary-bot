from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
from aiogram.fsm.state import State
from aiogram import Router

from config.logger_config import logger

class ReplyButton:
    def __init__(
            self,
            name: str,
            text: str
    ):
        self.name = name
        self.text = text
        self.button = self.get_button()

    def __repr__(self) -> str:
        return f"ReplyButton(name={self.name}, text='{self.text}')"

    def get_button(self) -> KeyboardButton:
        return KeyboardButton(text=self.get_text())

    def get_text(self) -> str:
        return self.text


class ReplyChooseButton(ReplyButton):
    def __init__(
            self,
            name: str,
            text: str,
            types: dict[str, str],
            ind: int = 0,
            pattern_full_name: str = "{}_{}"
    ):
        """

        :param text: str - ,
        :param ind: int - ,
        :param types: dict[str, str] - словарь параметров, которые выбираются,
            :key - системное название параметра,
            :var - текст параметра
        """
        self.curr_ind = ind
        self.types = types
        self.pattern_full_name = pattern_full_name
        super().__init__(name, text)

    def __repr__(self) -> str:
        return f"ReplyChooseButton(name={self.name}, text='{self.text}', curr_type='{self.get_type()}'"

    def change_type(self):
        self.curr_ind += 1
        self.curr_ind %= len(self.types)

        self.button = self.get_button()

    def get_type(self) -> str:
        return list(self.types.values())[self.curr_ind]

    def get_text(self) -> str:
        return self.get_pattern_text(text=self.text, param_type=self.get_type())

    def get_pattern_text(self, text: str, param_type: str) -> str:
        return f"[{param_type}] {text}"

    def get_full_name(self, name: str, param_name: str) -> str:
        return self.pattern_full_name.format(name, param_name)


class ReplyBoolButton(ReplyChooseButton):
    def __init__(
            self,
            text: str,
            name: str,
            name_false: str,
            name_true: str,
            value: bool = 0
    ):
        super().__init__(text=text, ind=value, name=name, types={name_false: "❌", name_true: "✅"})

    def __repr__(self) -> str:
        return f"ReplyBoolButton(name={self.name}, text='{self.text}', curr_type={self.get_type()}"

class Reply:
    def __init__(self, keyboards: list[list[list[ReplyButton]]], state: State, do_format: bool = True, size_w: int = 2, size_h: int = 3, ind: int = 0):
        """

        :param keyboards: list[list[dict[ReplyButton]]]
        первый list - список клавиатур
        второй list - список строк в клавиатуре
        третий list - список кнопок в строке
        (второй и третий list - матрица клавиатуры),
        :param size_w:
        :param size_h:
        :param ind:
        """
        self.button_next_name = "next"
        self.button_next_text = "▶️ Далее"
        self.button_back_name = "back"
        self.button_back_text = "🔙 Обратно"

        self.state = state

        self.size_w = size_w
        self.size_h = size_h

        self.curr_ind = ind

        self.keyboards = keyboards
        if do_format:
            self.format_grouped_keyboards()

        self.text_buttons: [str, str] = {} # key - имя кнопки, value - текст кнопки
        self.texts_buttons: [str, list] = {} # key - имя кнопки, value - список текстов кнопок (например у ChooseButton может быть несколько текстов, так как у неё несколько выборов)
        for keyboard in self.keyboards:
            for row_keyboard in keyboard:
                for button in row_keyboard:
                    button_name = button.name
                    if isinstance(button, ReplyChooseButton) or isinstance(button, ReplyBoolButton):
                        list_texts_buttons: [str] = []
                        for param_name, param_type in button.types.items():
                            full_name = button.get_full_name(name=button_name, param_name=param_name)
                            pattern_text = button.get_pattern_text(text=button.text, param_type=param_type)
                            self.text_buttons[full_name] = pattern_text
                            list_texts_buttons.append(pattern_text)
                        self.texts_buttons[button.name] = list_texts_buttons.copy()
                        list_texts_buttons.clear()
                    elif isinstance(button, ReplyButton):
                        self.text_buttons[button_name] = button.get_text()
                        self.texts_buttons[button_name] = [button.get_text()]
                    else:
                        logger.warning(f"Неизвестный класс кнопки: {type(button)}")

    def get_state(self) -> str:
        return self.state.state

    def get_button_next(self) -> ReplyButton:
        return ReplyButton(name=self.button_next_name, text=self.button_next_text)

    def get_button_next_text(self) -> str:
        return self.button_next_text

    def get_button_back(self) -> ReplyButton:
        return ReplyButton(name=self.button_back_name, text=self.button_back_text)

    def get_button_back_text(self) -> str:
        return self.button_back_text

    def format_grouped_keyboards(self):
        list_buttons: list[ReplyButton] = []
        for keyboard in self.keyboards:
            for row_keyboard in keyboard:
                for button in row_keyboard:
                    list_buttons.append(button)

        formated_keyboards: list[list[list[ReplyButton]]] = []
        curr_keyboard: list[list[ReplyButton]] = []
        curr_row_keyboard: list[ReplyButton] = []
        ind_row = 0
        ind_col = 0
        ind = 0
        for button in list_buttons:
            print(button, ind_col, ind_row)

            curr_row_keyboard.append(button)

            if ind_col == self.size_w - 1 or ind == len(list_buttons) - 1:
                curr_keyboard.append(curr_row_keyboard.copy())
                curr_row_keyboard.clear()
                if ind_row == self.size_h - 2 or ind == len(list_buttons) - 1:
                    curr_keyboard.append([self.get_button_next()])
                    formated_keyboards.append(curr_keyboard.copy())
                    curr_keyboard.clear()

            if ind_col == self.size_w - 1:
                if ind_row == self.size_h - 2:
                    ind_row = 0
                elif ind_col == self.size_w - 1:
                    ind_row += 1
                ind_col = 0
            else:
                ind_col += 1
            ind += 1

        # print(*formated_keyboards, sep="\n")
        self.keyboards = formated_keyboards

    def get_keyboard(self) -> list[list[KeyboardButton]]:
        return list(map(lambda buttons: list(map(lambda button: button.button, buttons)), self.keyboards[self.curr_ind]))

    def change_button_value(self, name: str):
        button = self.get_button(name)
        if isinstance(button, ReplyBoolButton) or isinstance(button, ReplyChooseButton):
            button.change_type()

    def get_button(self, name: str) -> ReplyButton:
        for row_buttons in self.keyboards[self.curr_ind]:
            for button in row_buttons:
                if button.name == name:
                    return button
        logger.warning("Указана имя на не существующую кнопку")

    def get_button_value(self, name: str):
        return self.get_button(name)

    def get_button_value(self, name: str):
        button = self.get_button(name)
        if isinstance(button, ReplyBoolButton) or isinstance(button, ReplyChooseButton):
            return button.get_type()

    def get_button_text(self, name: str) -> str:
        return self.text_buttons[name]

    def get_all_button_texts(self, name: str) -> list:
        return self.texts_buttons[name]

    def update_ind(self):
        self.curr_ind += 1
        self.curr_ind %= len(self.keyboards)

    def get_markup(self) -> ReplyKeyboardMarkup:
        reply_keyboard_markup = ReplyKeyboardMarkup(
            keyboard=self.get_keyboard(),
            resize_keyboard=True,
            one_time_keyboard=True
        )

        return reply_keyboard_markup