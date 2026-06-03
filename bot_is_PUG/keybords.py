from pyrogram.types import ReplyKeyboardMarkup
import buttons

main_keyboard = ReplyKeyboardMarkup(
 keyboard=[
 [buttons.time_button, buttons.help_button],
 [buttons.settings_button, buttons.calc_button],
 ],
 resize_keyboard=True,
)

settings_keyboard = ReplyKeyboardMarkup(
 keyboard=[
 [buttons.back_button],
 [buttons.paril_button,buttons.parol_button,buttons.listi_button]
 ],
 resize_keyboard=True,
)