from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message
)
from aiogram.types import CallbackQuery
from aiogram import F
from aiogram.utils.keyboard import InlineKeyboardBuilder

bot = Bot(token="8046632811:AAHSJlsiLy-YJOWbDzPA57r50Plegy4_HBg")
dp = Dispatcher()
delta = 0



def create_keyboard():
    kb_builder = InlineKeyboardBuilder()
    now = datetime.now()
    month = (now.month + delta - 1) % 12 + 1
    year = now.year + (now.month + delta - 1) // 12
    first_day = datetime(year=year, month=month, day=1)
    days_in_month = (first_day.replace(month=month % 12 + 1, day=1, year=year + month // 12) - timedelta(days=1)).day
    last_day = first_day.replace(month=month % 12 + 1, day=1, year=year + month // 12 ) - timedelta(days=1)
    last_day_last_month = (first_day - timedelta(days=1)).day
    weekdays = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    buttons = []
    buttons_day = []
    weekday_first = first_day.weekday()
    weekday_last = 6 - last_day.weekday()
    for weekday in range(last_day_last_month - weekday_first + 1, last_day_last_month + 1):
        button_3 = InlineKeyboardButton(text=f"{weekday}", callback_data="1")
        buttons.append(button_3)
    for day in range(1, days_in_month + 1):
        button_2 = InlineKeyboardButton(text=f"{day}", callback_data="1")
        buttons.append(button_2)
    for weekday1 in range(1, weekday_last + 1):
        button_3 = InlineKeyboardButton(text=f"{weekday1}", callback_data="1")
        buttons.append(button_3)
    for i in range(7):
        button_1 = InlineKeyboardButton(text=weekdays[i], callback_data="1")
        buttons_day.append(button_1)
    button_last_month = InlineKeyboardButton(text="<--", callback_data="last_month")
    button_next_month = InlineKeyboardButton(text="-->", callback_data="next_month")
    kb_builder.add(*buttons_day, *buttons, button_last_month, button_next_month)
    kb_builder.adjust(7, repeat=True)

    print(first_day)
    print(first_day.weekday())
    print(first_day.replace(month=now.month % 12 + 1, day=1) - timedelta(days=1))
    print(days_in_month)
    return kb_builder.as_markup()


@dp.message(CommandStart())
async def process_start_command(message: Message):
    await message.answer(
        text="Это календарь.", reply_markup=create_keyboard()
    )


@dp.callback_query(F.data == "last_month")
async def process_last_month(callback: CallbackQuery):
    global delta
    delta -= 1
    now = datetime.now()
    month = (now.month + delta - 1) % 12 + 1
    year = now.year + (now.month + delta - 1) // 12
    await callback.message.edit_text(text="предыдущий месяц", reply_markup=create_keyboard())

@dp.callback_query(F.data == "next_month")
async def process_next_month(callback:CallbackQuery):
    global delta
    delta += 1
    await callback.message.edit_text(text="следующий месяц", reply_markup=create_keyboard())


if __name__ == "__main__":
    dp.run_polling(bot)
