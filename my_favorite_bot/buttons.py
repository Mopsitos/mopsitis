from pyrogram.types import KeyboardButton
from pyrogram import emoji

# Объявляем кнопки как объекты Pyrogram
zap_button = KeyboardButton(f"{emoji.NOTEBOOK} Памятки")
find_by_id_button = KeyboardButton(f"{emoji.MAGNIFYING_GLASS_TILTED_LEFT} Найти питомца")

back_button = KeyboardButton(f"{emoji.BACK_ARROW} Назад")