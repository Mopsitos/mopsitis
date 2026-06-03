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
    name="School_Director_Bot",
    proxy=proxy_settings
)

# Кратковременная память бота для пошагового ввода (Стейты)
user_states = {}

# Название файла базы данных, который создастся в папке с проектом
DB_NAME = "school.db"


# =====================================================================
# 1. НАСТРОЙКА И АВТОМАТИЧЕСКОЕ ЗАПОЛНЕНИЕ БАЗЫ ДАННЫХ
# =====================================================================
def init_and_fill_db():
    """Создает таблицу учеников и автоматически заполняет её тестовыми классами."""
    # Открываем соединение с файлом school.db
    with sqlite3.connect(DB_NAME) as conn:
        # Создаем курсор — "указатель" для выполнения SQL-команд
        cursor = conn.cursor()

        # Шаг A: Создаем структуру таблицы (CREATE TABLE)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                class TEXT,
                parent TEXT,
                phone TEXT
            )
        """)

        # Проверяем, есть ли уже данные в таблице, чтобы не дублировать учеников
        cursor.execute("SELECT COUNT(*) FROM students")
        if cursor.fetchone()[0] == 0:

            # Автоматически генерируем 15 учеников для классов 1-А, 1-Б, 1-В (по 5 в каждом)
            classes = ['1-А', '1-Б', '1-В']
            demo_data = []

            student_number = 1
            for school_class in classes:
                for i in range(1, 6):  # По 5 учеников в каждом классе
                    demo_data.append((
                        f"Ученик {student_number}",
                        school_class,
                        f"Родитель {student_number}",
                        f"+7999000{student_number:02d}"
                    ))
                    student_number += 1

            # Шаг B: Заносим сгенерированный список в базу (INSERT INTO)
            cursor.executemany(
                "INSERT INTO students (name, class, parent, phone) VALUES (?, ?, ?, ?)",
                demo_data
            )

            # Шаг C: Фиксируем (сохраняем) изменения в файле на диске
            conn.commit()


# =====================================================================
# 2. ОБРАБОТЧИКИ СТАРТА И КОМАНДЫ НАЗАД
# =====================================================================

@bot.on_message(filters.command('start') | button_filter(buttons.back_button))
async def start_handler(client: Client, message: Message):
    # Если директор вернулся в меню, сбрасываем текущие шаги ввода
    user_states.pop(message.chat.id, None)
    await message.reply(
        '🎓 **Панель Директора школы готова к работе!**\n\n'
        'Вы можете просмотреть всю школу сразу или изменить данные учеников.',
        reply_markup=keyboards.main_keyboard
    )


# =====================================================================
# 3. СЦЕНАРИЙ: ПОКАЗАТЬ ВСЮ ШКОЛУ (Операция READ / Запрос SELECT)
# =====================================================================

@bot.on_message(button_filter(buttons.show_class_button))
async def show_all_school(client: Client, message: Message):
    """Сразу без лишних вопросов выводит список абсолютно всех учеников школы."""

    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        # Выбираем вообще все строки и все столбцы из таблицы (SELECT *)
        cursor.execute("SELECT id, name, class FROM students")

        # Вытаскиваем ВСЕ строки из базы (fetchall)
        results = cursor.fetchall()

    # Собираем красивый текстовый список школы
    response_text = "🏫 **Список всех учеников школы:**\n\n"
    for row in results:
        # row[0] — это id, row[1] — name, row[2] — class
        response_text += f"🆔 **ID: {row[0]}** | Класс: {row[2]} | {row[1]}\n"

    await message.reply(response_text, reply_markup=keyboards.main_keyboard)


# =====================================================================
# 4. СЦЕНАРИЙ: ПОИСК ПО ID УЧЕНИКА (Операция READ / Запрос SELECT)
# =====================================================================

@bot.on_message(button_filter(buttons.find_by_id_button))
async def find_by_id_start(client: Client, message: Message):
    # Переводим директора в режим ожидания ввода ID
    user_states[message.chat.id] = {"state": "waiting_for_id"}
    await message.reply("Введите уникальный ID ученика (число от 1 до 15):", reply_markup=keyboards.back_keyboard)


async def handle_find_by_id(client: Client, message: Message):
    student_id = message.text.strip()
    user_states.pop(message.chat.id, None)

    # Валидация: проверяем, что директор ввел именно цифру
    if not student_id.isdigit():
        await message.reply("❌ Ошибка ввода! ID ученика должен состоять только из цифр.",
                            reply_markup=keyboards.main_keyboard)
        return

    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        # Ищем строку, где id равен числу директора
        cursor.execute("SELECT name, class, parent, phone FROM students WHERE id = ?", (int(student_id),))

        # Вытаскиваем только ОДНУ строчку (fetchone), так как ID уникален
        result = cursor.fetchone()

    if result:
        name, school_class, parent, phone = result
        await message.reply(
            f"🆔 **Личная карточка ученика №{student_id}:**\n\n"
            f"👤 ФИО ребенка: {name}\n"
            f"🏫 Класс: {school_class}\n"
            f"👨‍👩‍👦 Родственник: {parent}\n"
            f"📱 Телефон связи: {phone}",
            reply_markup=keyboards.main_keyboard
        )
    else:
        await message.reply(f"❌ Ученик с ID {student_id} отсутствует в базе.", reply_markup=keyboards.main_keyboard)


# =====================================================================
# 5. СЦЕНАРИЙ: ИЗМЕНЕНИЕ ТЕЛЕФОНА (Операция UPDATE / Запрос UPDATE)
# =====================================================================

@bot.on_message(button_filter(buttons.update_phone_button))
async def update_phone_start(client: Client, message: Message):
    # Шаг 1: переводим в ожидание ID
    user_states[message.chat.id] = {"state": "waiting_for_update_id"}
    await message.reply("Введите ID ученика, контакты которого нужно изменить:", reply_markup=keyboards.back_keyboard)


async def handle_phone_update(client: Client, message: Message):
    chat_id = message.chat.id
    current_state = user_states[chat_id]

    # ШАГ 1: Директор отправил ID ученика
    if current_state["state"] == "waiting_for_update_id":
        student_id = message.text.strip()
        if not student_id.isdigit():
            user_states.pop(chat_id, None)
            await message.reply("❌ Ошибка ввода! ID должен быть числом.", reply_markup=keyboards.main_keyboard)
            return

        current_state["id"] = int(student_id)
        current_state["state"] = "waiting_for_new_phone"  # Переключаем шаг
        await message.reply(f"Введите новый номер телефона для родителя ученика №{student_id}:")

    # ШАГ 2: Директор отправил новый номер телефона
    elif current_state["state"] == "waiting_for_new_phone":
        new_phone = message.text.strip()
        student_id = current_state["id"]
        user_states.pop(chat_id, None)  # Процесс завершен, очищаем стейт

        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            # Выполняем SQL команду UPDATE
            cursor.execute("UPDATE students SET phone = ? WHERE id = ?", (new_phone, student_id))
            conn.commit()

            # Проверяем, изменилась ли хоть одна строчка в реальности
            changes = conn.total_changes

        if changes > 0:
            await message.reply(f"✅ База данных обновлена! Новый телефон успешно сохранен для ID {student_id}.",
                                reply_markup=keyboards.main_keyboard)
        else:
            await message.reply(f"❌ Изменения не внесены. Ученик под ID {student_id} не найден.",
                                reply_markup=keyboards.main_keyboard)


@bot.on_message(button_filter(buttons.update_parents_button))
async def update_parents_start(client: Client, message: Message):
    # Шаг 1: переводим в ожидание ID
    user_states[message.chat.id] = {"state": "waiting_for_update_parent_id"}
    await message.reply("Введите ID ученика, контакты которого нужно изменить:", reply_markup=keyboards.back_keyboard)


async def handle_parents_update(client: Client, message: Message):
    chat_id = message.chat.id
    current_state = user_states[chat_id]

    # ШАГ 1: Директор отправил ID ученика
    if current_state["state"] == "waiting_for_update_parent_id":
        student_id = message.text.strip()
        if not student_id.isdigit():
            user_states.pop(chat_id, None)
            await message.reply("❌ Ошибка ввода! ID должен быть числом.", reply_markup=keyboards.main_keyboard)
            return

        current_state["id"] = int(student_id)
        current_state["state"] = "waiting_for_new_parents"  # Переключаем шаг
        await message.reply(f"Введите новое ФИО родителя ученика №{student_id}:")

    # ШАГ 2: Директор отправил новый номер телефона
    elif current_state["state"] == "waiting_for_new_parents":
        new_parents = message.text.strip()
        student_id = current_state["id"]
        user_states.pop(chat_id, None)  # Процесс завершен, очищаем стейт

        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            # Выполняем SQL команду UPDATE
            cursor.execute("UPDATE students SET parent = ? WHERE id = ?", (new_parents, student_id))
            conn.commit()

            # Проверяем, изменилась ли хоть одна строчка в реальности
            changes = conn.total_changes

        if changes > 0:
            await message.reply(f"✅ База данных обновлена! Новое ФИО родителя успешно сохранено для ID {student_id}.",
                                reply_markup=keyboards.main_keyboard)
        else:
            await message.reply(f"❌ Изменения не внесены. Ученик под ID {student_id} не найден.",
                                reply_markup=keyboards.main_keyboard)

# =====================================================================
# 6. ЕДИНЫЙ ДИСПЕТЧЕР ДЛЯ ТЕКСТОВЫХ СООБЩЕНИЙ
# =====================================================================
@bot.on_message(filters.text & ~filters.regex(r"^/"))
async def text_dispatcher(client: Client, message: Message):
    chat_id = message.chat.id

    # Если бот не ждет от этого пользователя никаких данных — ничего не делаем
    if chat_id not in user_states:
        return

    # Извлекаем текущий шаг пользователя
    state = user_states[chat_id]["state"]

    # Перенаправляем текст в нужный сценарий в зависимости от шага
    if state == "waiting_for_id":
        await handle_find_by_id(client, message)
    elif state in ["waiting_for_update_id", "waiting_for_new_phone"]:
        await handle_phone_update(client, message)
    elif state in ["waiting_for_update_parent_id", "waiting_for_new_parents"]:
        await handle_parents_update(client, message)


# Точка входа в программу
if __name__ == "__main__":
    init_and_fill_db()  # Инициализируем и проверяем базу данных
    bot.run()  # Запускаем бота Pyrogram