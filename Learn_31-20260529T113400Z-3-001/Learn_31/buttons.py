from pyrogram.types import KeyboardButton
from pyrogram import emoji

# Объявляем кнопки как объекты Pyrogram
show_class_button = KeyboardButton("🏫 Список школы")
find_by_id_button = KeyboardButton("🆔 Найти по ID")
update_phone_button = KeyboardButton("📱 Изменить телефон")
update_parents_button = KeyboardButton("👪 Изменить родителей")

back_button = KeyboardButton(f"{emoji.BACK_ARROW} Назад")