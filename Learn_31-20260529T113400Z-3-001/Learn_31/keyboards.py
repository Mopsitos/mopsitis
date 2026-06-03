from pyrogram.types import ReplyKeyboardMarkup
import buttons

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [buttons.show_class_button],
        [buttons.find_by_id_button, buttons.update_phone_button, buttons.update_parents_button]
    ],
    resize_keyboard=True
)

back_keyboard = ReplyKeyboardMarkup(
    keyboard=[[buttons.back_button]],
    resize_keyboard=True
)