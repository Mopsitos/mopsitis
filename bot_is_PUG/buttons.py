from pyrogram.types import KeyboardButton, InlineKeyboardButton
from pyrogram import emoji



back_button = KeyboardButton(f"{emoji.BACK_ARROW} Назад")

time_button = KeyboardButton(f"{emoji.ALARM_CLOCK} Время")
help_button = KeyboardButton(f"{emoji.WHITE_QUESTION_MARK} Помощь")
settings_button = KeyboardButton(f"{emoji.GEAR} Менеджер паролей")
calc_button = KeyboardButton(f"{emoji.PAPERCLIP} Калькулятор")
paril_button = KeyboardButton(f"{emoji.LOCKED} Сохранение паролей")
parol_button = KeyboardButton(f"{emoji.UNLOCKED} Выдача паролей")
listi_button = KeyboardButton(f"{emoji.SMILING_FACE_WITH_OPEN_HANDS} Выдача всех паролей")
movie_button = KeyboardButton(f"{emoji.FILM_PROJECTOR} Фильм")
weather_button = KeyboardButton(f"{emoji.SUN_BEHIND_CLOUD} Погода")
random_film_inline_button = InlineKeyboardButton(f" Случайный фильм", "random_film")
search_film_inline_button = InlineKeyboardButton(f" Найти фильм", "search_film")