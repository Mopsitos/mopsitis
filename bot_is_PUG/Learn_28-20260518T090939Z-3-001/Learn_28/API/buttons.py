from pyrogram.types import KeyboardButton, InlineKeyboardButton
from pyrogram import emoji

# UI Elements Layer: Добавлены специализированные кнопки под внешние API
back_button = KeyboardButton(f"{emoji.BACK_ARROW} Назад")
help_button = KeyboardButton(f"{emoji.WHITE_QUESTION_MARK} Помощь")
settings_button = KeyboardButton(f"{emoji.GEAR} Настройки")

# Новые кнопки вместо калькулятора и времени
movie_button = KeyboardButton(f"{emoji.FILM_PROJECTOR} Фильм")
weather_button = KeyboardButton(f"{emoji.SUN_BEHIND_CLOUD} Погода")
random_film_inline_button = InlineKeyboardButton(f" Случайный фильм", "random_film")
search_film_inline_button = InlineKeyboardButton(f" Найти фильм", "search_film")
dog_button = KeyboardButton(f"{emoji.DOG} Собачки")
new_dog_inline_button = InlineKeyboardButton(f" Новый пёсель", "new_dog")
