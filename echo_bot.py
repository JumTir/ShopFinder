from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from config import bot_token


bot = Bot(token=bot_token)
dp = Dispatcher()


@dp.message(Command(commands=["start"]))
async def process_start_command(message: Message):
    await message.answer("Привет!\n жжжж")


@dp.message(Command(commands=['help']))
async def process_help_command(message: Message):
    await message.answer('напиши мне что-нибудь')


@dp.message()
async def send_echo(message: Message):
    await message.reply(text=message.text)


dp.run_polling(bot)
