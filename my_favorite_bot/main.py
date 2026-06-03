import sqlite3
from pyrogram import Client, filters
from pyrogram.types import Message

import config
import buttons
import keyboards
from custom_filters import button_filter

# Настройки прокси для подключения к Telegram
proxy_settings = {
    "hostname": "127.0.0.1",
    "port": 12334,
    "scheme": "http"
}

# Инициализируем нашего бота директора школы
bot = Client(
    api_id=config.API_ID,
    api_hash=config.API_HASH,
    bot_token=config.BOT_TOKEN,
    name="HotDog_Bot",
    proxy=proxy_settings
)
DB_NAME = 'dog.db'
user_states = {}
def init_and_fill_db():
    """Создает таблицу учеников и автоматически заполняет её тестовыми классами."""
    # Открываем соединение с файлом school.db
    with sqlite3.connect(DB_NAME) as conn:
        # Создаем курсор — "указатель" для выполнения SQL-команд
        cursor = conn.cursor()

        # Шаг A: Создаем структуру таблицы (CREATE TABLE)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS animals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                class TEXT,
                zam TEXT
            )
        """)
        conn.commit()
@bot.on_message(filters.command('start') | button_filter(buttons.back_button))
async def start_handler(client: Client, message: Message):
    # Если директор вернулся в меню, сбрасываем текущие шаги ввода
    add_animal("Борис", "Пёсик", "Не в меру упитанный")
    user_states.pop(message.chat.id, None)
    await message.reply(
        ' **Привет! Я ХотДог-бот! Я помогу тебе запомнить всё про твоего питомца!**\n\n'
        'Ты можешь написать сюда что надо для твоего питомца, а также я дам тебе полезные советы!',
        reply_markup=keyboards.main_keyboard
    )

def add_animal( name: str, animal_class: str, zam: str):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO animals (name, class, zam) VALUES (?, ?, ?)",
            (name, animal_class, zam)
        )
        conn.commit()

@bot.on_message(button_filter(buttons.find_by_id_button))
async def find_by_id_start(client: Client, message: Message):
    # Переводим директора в режим ожидания ввода ID
    user_states[message.chat.id] = {"state": "waiting_for_id"}
    await message.reply("Введите уникальный ID питомца:", reply_markup=keyboards.back_keyboard)


async def handle_find_by_id(client: Client, message: Message):
    student_id = message.text.strip()
    user_states.pop(message.chat.id, None)

    # Валидация: проверяем, что директор ввел именно цифру
    if not student_id.isdigit():
        await message.reply("❌ Ошибка ввода! ID питомца должен состоять только из цифр.",
                            reply_markup=keyboards.main_keyboard)
        return

# @bot.on_message(button_filter(buttons.update_parents_button))
# async def update_parents_start(client: Client, message: Message):
#     # Шаг 1: переводим в ожидание ID
#     user_states[message.chat.id] = {"state": "waiting_for_update_parent_id"}
#     await message.reply("Введите ID ученика, контакты которого нужно изменить:", reply_markup=keyboards.back_keyboard)
#
#
# async def handle_parents_update(client: Client, message: Message):
#     chat_id = message.chat.id
#     current_state = user_states[chat_id]
#
#     # ШАГ 1: Директор отправил ID ученика
#     if current_state["state"] == "waiting_for_update_parent_id":
#         student_id = message.text.strip()
#         if not student_id.isdigit():
#             user_states.pop(chat_id, None)
#             await message.reply("❌ Ошибка ввода! ID должен быть числом.", reply_markup=keyboards.main_keyboard)
#             return
#
#         current_state["id"] = int(student_id)
#         current_state["state"] = "waiting_for_new_parents"  # Переключаем шаг
#         await message.reply(f"Введите новое ФИО родителя ученика №{student_id}:")
#
#     # ШАГ 2: Директор отправил новый номер телефона
#     elif current_state["state"] == "waiting_for_new_parents":
#         new_parents = message.text.strip()
#         student_id = current_state["id"]
#         user_states.pop(chat_id, None)  # Процесс завершен, очищаем стейт
#
#         with sqlite3.connect(DB_NAME) as conn:
#             cursor = conn.cursor()
#             # Выполняем SQL команду UPDATE
#             cursor.execute("UPDATE students SET parent = ? WHERE id = ?", (new_parents, student_id))
#             conn.commit()
#
#             # Проверяем, изменилась ли хоть одна строчка в реальности
#             changes = conn.total_changes
#
#         if changes > 0:
#             await message.reply(f"✅ База данных обновлена! Новое ФИО родителя успешно сохранено для ID {student_id}.",
#                                 reply_markup=keyboards.main_keyboard)
#         else:
#             await message.reply(f"❌ Изменения не внесены. Ученик под ID {student_id} не найден.",
#                                 reply_markup=keyboards.main_keyboard)
bot.run()  # Запускаем бота Pyrogram