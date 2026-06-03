import time
import random
import buttons
import keybords
from castom_filtres import button_filter

from pyrogram import Client, filters
from pyrogram.types import Message
import operator
import config
proxy_settings = {
    "hostname": "127.0.0.1",
    "port": 12334,
    "scheme": "http"
}
basa = {


}

bot = Client(
 api_id=config.API_ID,
 api_hash=config.API_HASH,
 bot_token=config.BOT_TOKEN,
 name="pug_bot", # можно указать любое имя
 proxy=proxy_settings
)
@bot.on_message(filters=filters.command('start') | button_filter(buttons.back_button))
async def start_bot(client: Client, message: Message):
   await message.reply(
      'Добро пожаловать в мой бот! Здесь будет интересно!',
      reply_markup=keybords.main_keyboard)


@bot.on_message(filters=filters.command("time") | button_filter(buttons.time_button))
async def time_command(client: Client, message: Message):
    current_time = time.strftime("%H:%M:%S")
    await message.reply(f"Текущее время: {current_time}")

@bot.on_message(filters=filters.command("calc") | button_filter(buttons.calc_button))
async def calc_command(client: Client, message: Message):
    ops = {
        "+": operator.add, "-": operator.sub,
        "*": operator.mul, "/": operator.truediv,
    }
    if not message.command or len(message.command) != 4:
        return await message.reply(
            "Введите число 1, оператор и число 2 для результата.\n"
            "Пример: `/calc 5 + 5`"
        )
    _, left, op, right = message.command
    op = ops.get(op)
    if op is None:
        return await message.reply("Неизвестный оператор")
    if not left.isdigit() or not right.isdigit():
        return await message.reply("Аргументы должны быть числами")
    left, right = int(left), int(right)
    await message.reply(f"Результат: {op(left, right)}")



@bot.on_message(filters=filters.command("set_pass") | button_filter(buttons.paril_button))
async def pass_command(client: Client, message: Message):
    if not message.command:
        return await message.reply(
            "Введите число откуда пароль, и сам пароль для результата.\n"
            "Пример: `/set_pass steam 1f7bot3fath`"
        )

    user_id = message.from_user.id
    resource = message.command[1].lower()
    password = message.command[2]

    if user_id not in basa:
        basa[user_id] = {}

    basa[user_id][resource] = password
    await message.reply("Пароль успешно сохранён!")


@bot.on_message(filters=filters.command("get_pass") | button_filter(buttons.parol_button))
async def pass_command(client: Client, message: Message):
    if not message.command:
        return await message.reply(
            "Введите сайт откуда пароль для результата.\n"
            "Пример: `/get_pass steam`"
        )
    user_id = message.from_user.id
    resource = message.command[1].lower()

    user_data = basa.get(user_id, {})
    password = user_data.get(resource)
    await message.reply(f"Ваш пароль от {resource}: {password}")


@bot.on_message(filters.command("list") | button_filter(buttons.listi_button))
async def list_resources(client: Client, message: Message):
    user_id = message.from_user.id
    user_data = basa.get(user_id, {})

    if not user_data:
        return await message.reply("Твой список пуст.")

    # Используем .items() чтобы получить ресурс и пароль одновременно
    resources = "\n".join(f" {res} — {password}" for res, password in user_data.items())
    await message.reply(f"Твои сохраненные данные:\n{resources}")
@bot.on_message(filters=filters.command('settings') | button_filter(buttons.settings_button))
async def settings_command(client: Client, message: Message):
    await message.reply(
        "Меню настроек:",
        reply_markup=keybords.settings_keyboard
    )

















bot.run()
