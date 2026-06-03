from pyrogram import Client, filters
from pyrogram.types import Message
from pyrogram.enums import ChatAction
from google import genai

import config

# Настройки прокси-сервера для локального обхода сетевых ограничений РФ
proxy_settings = {
    "hostname": "127.0.0.1",
    "port": 12334,
    "scheme": "http"
}

# Инициализация клиента Telegram (MTProto протокол)
bot = Client(
    api_id=config.API_ID,
    api_hash=config.API_HASH,
    bot_token=config.BOT_TOKEN,
    name="My_really_cool_bot_bot",
    proxy=proxy_settings
)

# Инициализация официального клиента ИИ Google Gemini
ai_client = genai.Client(api_key=config.GEMINI_API_KEY)


@bot.on_message(filters.command('start'))
async def start_bot(client: Client, message: Message):
    """
    Хэндлер реагирует только на команду /start.
    Отправляет приветственное сообщение.
    """
    await message.reply(
        'Привет! Я подключен к нейросети Gemini. '
        'У меня нет кнопок — просто напиши мне любой вопрос или тему, и мы пообщаемся!'
    )


@bot.on_message(filters.text & ~filters.command('start'))
async def ai_chat_handler(client: Client, message: Message):
    """
    Главный хэндлер. Перехватывает любые текстовые сообщения (кроме /start)
    и пересылает их напрямую в искусственный интеллект.
    """
    # 1. СУПЕР-ЗАЩИТА: Проверяем, что message.text вообще существует и это строка
    if not message.text or not isinstance(message.text, str):
        return

    # 2. Очищаем текст от пробелов и проверяем, не пустой ли он
    user_text = message.text.strip()
    if not user_text:
        return

    # Включаем индикатор "typing..." (Бот печатает...) в чате Telegram
    await client.send_chat_action(chat_id=message.chat.id, action=ChatAction.TYPING)

    try:
        # Асинхронный запрос к языковой модели Gemini 2.5 Flash
        response = ai_client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_text  # Передаем уже проверенный и очищенный текст
        )

        # Проверка ответа: если ИИ вернул текст, отправляем его пользователю
        if response.text:
            await message.reply(response.text)
        else:
            await message.reply("ИИ прислал пустой ответ. Попробуй спросить по-другому.")

    except Exception as error:
        # Отлов сетевых ошибок, проблем с прокси или невалидным API-ключом
        await message.reply(f"Произошла ошибка при обращении к ИИ: {str(error)}")


# Запуск бесконечного цикла прослушивания серверов Telegram (Polling)
bot.run()