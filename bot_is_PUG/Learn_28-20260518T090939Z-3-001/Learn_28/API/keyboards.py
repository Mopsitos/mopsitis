from pyrogram.types import ReplyKeyboardMarkup,InlineKeyboardMarkup

import buttons

# Layout Layer: Пересборка сетки интерфейса под новые кнопки Фильма и Погоды
main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [buttons.movie_button, buttons.weather_button,buttons.dog_button],
        [buttons.help_button, buttons.settings_button],
    ],
    resize_keyboard=True,
)

settings_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [buttons.back_button],
    ],
    resize_keyboard=True,
)

film_inline_keyboard = InlineKeyboardMarkup(
 [
 [buttons.random_film_inline_button],
 [buttons.search_film_inline_button],
 ],
)

dog_inline_keyboard = InlineKeyboardMarkup(
 [
 [buttons.new_dog_inline_button],
 ],
)
