from bot_session import Form_Session

from keyboards.reply import Reply, ReplyButton, ReplyChooseButton, ReplyBoolButton

reply_keyboards_general_menu = [
    [
        [ReplyButton(name="default_1", text="Обычная 1")],
        [ReplyButton(name="default_2", text="Обычная 2")],
        [ReplyButton(name="default_3", text="Обычная 3")],
        [ReplyButton(name="default_4", text="Обычная 4")],
        [ReplyButton(name="default_5", text="Обычная 5")],
        [ReplyChooseButton(name="choose", text="Выбор", types={"1": "первый", "2": "середина", "3": "последний"})],
        [ReplyBoolButton(name="bool", text="Булевая", name_true="true", name_false="false")],
    ]
]
reply_general_menu = Reply(
    keyboards=reply_keyboards_general_menu,
    do_format=True,
    state=Form_Session.GENERAL_MENU
)
