from pprint import pprint
import json
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message
from config import bot_token
import random
import pickle

bot = Bot(token=bot_token)
dp = Dispatcher()
with open('data.pickle', "rb") as f:
    users = pickle.load(f)


def my_start_filter(message: Message) -> bool:
    return message.text == '/start'


@dp.message(lambda x: x.text == "/start")
async def process_start_command(message: Message):
    pprint(message)
    print(users)
    if message.from_user.id not in users:
        users[message.from_user.id] = {
            "in_game": False,
            "secret_number": -1,
            "attempts": -1,
            "total_games": 0,
            "wins": 0
        }
        with open("data.pickle", "wb") as f:
            pickle.dump(users, f)
    if not users[message.from_user.id]["in_game"]:
        await message.answer(
            f"Привет, {message.chat.first_name}!\nнапиши команду /start_game, чтобы начать игру 'Угадай число'.\nЕсли не знаешь о чём эта игра введи команду /help .")
    else:
        await message.answer(f"Ты прямо сейчас в игре. Если хочешь закончить напиши команду /cancel")


@dp.message(Command(commands=['help']))
async def process_help_command(message: Message):
    if not users[message.from_user.id]["in_game"]:
        await message.answer(
            "В игре 'Угадай число' ты должен угадать число от 1 до 100,\nчтобы начать игру напишите команду /start_game.\nА если хочешь узнать свою статистику, напиши команду /stat")
    else:
        await message.answer(f"Ты прямо сейчас в игре. Если хочешь закончить напиши команду /cancel")


@dp.message(Command(commands=['stat']))
async def process_stat_command(message: Message):
    if not users[message.from_user.id]["in_game"]:
        await message.answer(
            f"Твоя статистика:\n кол-во игр: {users[message.from_user.id]['total_games']},\n всего игр выиграно: {users[message.from_user.id]['wins']}")
    else:
        await message.answer(f"Ты прямо сейчас в игре. Если хочешь закончить напиши команду /cancel")


@dp.message(Command(commands=['start_game']))
async def process_start_game_command(message: Message):
    if not users[message.from_user.id]["in_game"]:
        users[message.from_user.id]["in_game"] = True
        users[message.from_user.id]["secret_number"] = random.randint(1, 100)
        users[message.from_user.id]["attempts"] = random.randint(3, 5)
        with open("data.pickle", "wb") as f:
            pickle.dump(users, f)
        print(users[message.from_user.id]["secret_number"])
        await message.answer(
            f"Напиши число от 1 до 100 или команду /cancel\nу тебя есть {users[message.from_user.id]['attempts']} попыток.\nУдачи!")
    else:
        await message.answer(f"Ты прямо сейчас в игре. Если хочешь закончить напиши команду /cancel")


@dp.message(lambda x: x.text and x.text.isdigit() and 1 <= int(x.text) <= 100)
async def process_numbers_answer(message: Message):
    if users[message.from_user.id]["in_game"]:
        users[message.from_user.id]["attempts"] -= 1
        if users[message.from_user.id]["attempts"] > 0:
            if int(message.text) == users[message.from_user.id]["secret_number"]:
                await message.answer(
                    f"Правильно, ты угадал! Число было {users[message.from_user.id]['secret_number']}.\nУ тебя оставалось {users[message.from_user.id]['attempts']} попыток")
                users[message.from_user.id]["in_game"] = False
                users[message.from_user.id]["secret_number"] = -1
                users[message.from_user.id]["attempts"] = -1
                users[message.from_user.id]["total_games"] += 1
                users[message.from_user.id]["wins"] += 1
                with open("data.pickle", "wb") as f:
                    pickle.dump(users, f)
            elif int(message.text) > users[message.from_user.id]["secret_number"]:
                await message.answer(
                    f"Неправильно( Загаданное число меньше чем твоё.\nУ тебя осталось {users[message.from_user.id]['attempts']} попыток.")
            elif int(message.text) < users[message.from_user.id]["secret_number"]:
                await message.answer(
                    f"Неправильно( Загаданное число больше чем твоё.\nУ тебя осталось {users[message.from_user.id]['attempts']} попыток.")
        else:
            await message.answer(f"Ты проиграл!\nУ тебя кончились попытки. Чтобы сыграть снова напиши /start_game")
            users[message.from_user.id]["in_game"] = False
            users[message.from_user.id]["secret_number"] = -1
            users[message.from_user.id]["attempts"] = -1
            users[message.from_user.id]["total_games"] += 1
            with open("data.pickle", "wb") as f:
                pickle.dump(users, f)


@dp.message(Command(commands=['cancel']))
async def process_cancel_command(message: Message):
    if users[message.from_user.id]["in_game"]:
        await message.answer(f"Ладно, если захочешь ещё поиграть напиши /start_game")
        users[message.from_user.id]["in_game"] = False
        users[message.from_user.id]["secret_number"] = -1
        users[message.from_user.id]["attempts"] = -1
        with open("data.pickle", "wb") as f:
            pickle.dump(users, f)


dp.run_polling(bot)
