import urllib.parse
import random
import aiohttp
from pyrogram import Client, filters
from pyrogram.types import Message, CallbackQuery
from pyrogram.enums import ChatAction
from pyrogram.types import InputMediaPhoto
import config
import buttons
import keyboards
from custom_filters import button_filter

# =====================================================================
# 1. SETUP & STATE (НАСТРОЙКИ И ПАМЯТЬ БОТА)
# =====================================================================

proxy_settings = {
    "hostname": "127.0.0.1",
    "port": 12334,
    "scheme": "http"
}

# Инициализация клиента Pyrogram (наш бот)
bot = Client(
    api_id=config.API_ID,
    api_hash=config.API_HASH,
    bot_token=config.BOT_TOKEN,
    name="My_really_cool_bot_bot",
    proxy=proxy_settings
)

# Словарь для хранения "состояний" (State Machine).
# Это кратковременная память бота. Здесь мы запоминаем,
# что конкретный пользователь (по его chat_id) должен отправить текст.
user_states = {}


# =====================================================================
# 2. EXTERNAL API SERVICES (РАБОТА С ВНЕШНИМИ СЕРВЕРАМИ)
# =====================================================================
# В идеале эти функции не должны ничего знать про бота.
# Они просто делают HTTP-запрос в интернет и возвращают готовый текст и картинку.

async def fetch_weather() -> str:
    """Запрашивает погоду в Москве через Open-Meteo API."""
    api_url = "https://api.open-meteo.com/v1/forecast?latitude=55.7558&longitude=37.6173&current=temperature_2m,wind_speed_10m"

    # aiohttp.ClientSession — это асинхронный браузер без интерфейса.
    # Он позволяет отправлять запросы и не блокировать работу (бот не "зависает").
    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(api_url) as response:
                if response.status != 200:
                    return f"Ошибка сервера погоды. Код: {response.status}"

                # Читаем ответ сервера в формате JSON (словарь)
                payload = await response.json()
                current = payload.get("current", {})

                temp = current.get("temperature_2m", "—")
                wind = current.get("wind_speed_10m", "—")

                return f"🌤️ **Погода в Москве сейчас:**\nТемпература: {temp}°C\nСкорость ветра: {wind} км/ч"
        except Exception as e:
            return f"Ошибка сети: {e}"


async def fetch_random_movie() -> tuple[str, str | None]:
    """Запрашивает случайный фильм из ТОП-250 Кинопоиска. Возвращает (текст, url_постера)."""
    page = random.randint(1, 5)
    api_url = f"https://kinopoiskapiunofficial.tech/api/v2.2/films/collections?type=TOP_250_MOVIES&page={page}"
    headers = {"X-API-KEY": config.KINOPOISK_API_KEY, "Content-Type": "application/json"}

    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(api_url, headers=headers) as response:
                if response.status != 200:
                    return f"Ошибка API Кинопоиска. Код: {response.status}", None

                payload = await response.json()
                items = payload.get("items", [])

                if not items:
                    return "Список фильмов пуст.", None

                # Выбираем случайный элемент из полученного списка
                movie = random.choice(items)

                title = movie.get("nameRu", "Нет названия")
                en_title = movie.get("nameEn") or movie.get("nameOriginal")
                en_title_str = f" ({en_title})" if en_title else ""

                # Формируем итоговую карточку
                text = (
                    f"🎬 **Случайный фильм из ТОП-250:**\n\n"
                    f"Название: {title}{en_title_str}\n"
                    f"Год: {movie.get('year', '—')}\n"
                    f"Рейтинг: ★ {movie.get('ratingKinopoisk', '—')}\n"
                    f"Ссылка: https://www.kinopoisk.ru/film/{movie.get('kinopoiskId')}/"
                )
                return text, movie.get("posterUrlPreview")
        except Exception as e:
            return f"Сетевая ошибка: {e}", None

async def fetch_random_dog() -> str | None:
    """Requests a random dog image URL from Dog API."""
    api_url = "https://dog.ceo/api/breeds/image/random"

    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(api_url) as response:
                if response.status != 200:
                    return None

                payload = await response.json()
                return payload.get("message")  # Contains the image URL
        except Exception:
            return None


async def search_movie_by_name(query: str) -> tuple[str, str | None]:
    """Ищет фильм по названию. Возвращает (текст, url_постера)."""
    # urllib.parse.quote превращает пробелы и русские буквы в формат, понятный для URL (например, %20)
    encoded_query = urllib.parse.quote(query)
    api_url = f"https://kinopoiskapiunofficial.tech/api/v2.1/films/search-by-keyword?keyword={encoded_query}&page=1"
    headers = {"X-API-KEY": config.KINOPOISK_API_KEY, "Content-Type": "application/json"}

    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(api_url, headers=headers) as response:
                if response.status != 200:
                    return f"Ошибка API. Код: {response.status}", None

                payload = await response.json()
                films = payload.get("films", [])

                if not films:
                    return f"По запросу «{query}» ничего не найдено.", None

                # Берем самый первый (наиболее подходящий) результат из поиска
                movie = films[0]

                title = movie.get("nameRu", "Нет названия")
                en_title = movie.get("nameEn")
                en_title_str = f" ({en_title})" if en_title else ""

                text = (
                    f"🔍 **Результат поиска:**\n\n"
                    f"Название: {title}{en_title_str}\n"
                    f"Год: {movie.get('year', '—')}\n"
                    f"Рейтинг: ★ {movie.get('rating', '—')}\n"
                    f"Ссылка: https://www.kinopoisk.ru/film/{movie.get('filmId')}/"
                )
                return text, movie.get("posterUrlPreview")
        except Exception as e:
            return f"Сетевая ошибка: {e}", None


# =====================================================================
# 3. HANDLERS (ОБРАБОТЧИКИ СОБЫТИЙ)
# =====================================================================
# Декораторы (@bot.on_...) — это ловушки. Они говорят боту:
# "Слушай Telegram. Если придет сообщение, подходящее под эти фильтры — запускай эту функцию".

@bot.on_message(filters.command('start') | button_filter(buttons.back_button))
async def start_handler(client: Client, message: Message):
    await message.reply(
        'Добро пожаловать! Нажимай на кнопки, чтобы получить данные из интернета!',
        reply_markup=keyboards.main_keyboard
    )


@bot.on_message(filters.command('help') | button_filter(buttons.help_button))
async def help_handler(client: Client, message: Message):
    await message.reply('Используй кнопки меню для запроса погоды или фильмов.')


@bot.on_message(filters.command('settings') | button_filter(buttons.settings_button))
async def settings_handler(client: Client, message: Message):
    await message.reply("Меню настроек:", reply_markup=keyboards.settings_keyboard)


@bot.on_message(filters.command('weather') | button_filter(buttons.weather_button))
async def weather_handler(client: Client, message: Message):
    await client.send_chat_action(message.chat.id, ChatAction.TYPING)
    # Вызываем нашу логику, получаем готовый текст и отправляем
    text = await fetch_weather()
    await message.reply(text)


@bot.on_message(filters.command('movie') | button_filter(buttons.movie_button))
async def movie_handler(client: Client, message: Message):
    await client.send_chat_action(message.chat.id, ChatAction.UPLOAD_PHOTO)

    # Получаем данные о фильме из функции бизнес-логики
    text, photo_url = await fetch_random_movie()

    # Если постер есть — шлем картинку с подписью. Если нет — просто текст.
    if photo_url:
        await message.reply_photo(photo=photo_url, caption=text, reply_markup=keyboards.film_inline_keyboard)
    else:
        await message.reply(text, reply_markup=keyboards.film_inline_keyboard)

@bot.on_message(filters.command('dog') | button_filter(buttons.dog_button))
async def dog_handler(client: Client, message: Message):
    await client.send_chat_action(message.chat.id, ChatAction.UPLOAD_PHOTO)

    photo_url = await fetch_random_dog()

    if photo_url:
        await message.reply_photo(photo=photo_url, caption="🐶 Here is your random dog!", reply_markup=keyboards.dog_inline_keyboard)
    else:
        await message.reply("❌ Failed to get a dog image. Try again later.")

@bot.on_callback_query(filters.regex(r"^dogs_random$"))
async def dogs_random_inline_button_callback(client: Client, query: CallbackQuery):
    # Обязательно убираем анимацию загрузки на кнопке
    await query.answer()

    dog = await fetch_random_dog()
    if dog:
        try:
            # Заменяем старое фото на новое
            await query.message.edit_media(
                media=InputMediaPhoto(dog),
                reply_markup=keyboards.dog_inline_keyboard,
            )
        except Exception as e:
            print(f"Ошибка обновления фото собаки: {e}")

@bot.on_callback_query()
async def callback_handler(client: Client, callback_query: CallbackQuery):
    """Единый диспетчер для всех инлайн-кнопок."""
    await callback_query.answer()

    chat_id = callback_query.message.chat.id
    data = callback_query.data

    if data == "random_film":
        text, photo_url = await fetch_random_movie()
        if photo_url:
            await callback_query.message.reply_photo(
                photo=photo_url, caption=text, reply_markup=keyboards.film_inline_keyboard
            )
        else:
            await callback_query.message.reply(text, reply_markup=keyboards.film_inline_keyboard)

    elif data == "search_film":
        user_states[chat_id] = "waiting_for_movie_name"
        await callback_query.message.reply("Введи название фильма для поиска:")


@bot.on_message(filters.text & ~filters.regex(r"^/"))
async def text_handler(client: Client, message: Message):
    """Ловит любой текст, который не начинается со слэша (не команды)."""
    chat_id = message.chat.id

    # Проверяем память: ждем ли мы от этого пользователя название фильма?
    if user_states.get(chat_id) == "waiting_for_movie_name":
        # Если да, удаляем его из памяти, чтобы бот не искал фильмы на каждое его сообщение
        user_states.pop(chat_id, None)

        await client.send_chat_action(chat_id, ChatAction.TYPING)

        # Передаем текст пользователя в функцию поиска
        text, photo_url = await search_movie_by_name(message.text)

        if photo_url:
            await message.reply_photo(photo=photo_url, caption=text, reply_markup=keyboards.film_inline_keyboard)
        else:
            await message.reply(text)


if __name__ == "__main__":
    bot.run()