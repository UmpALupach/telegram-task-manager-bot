from aiogram import types, Dispatcher
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from keyboards.menu import priority_keyboard
from keyboards.menu import main_menu
from utils.storage import load_tasks, save_tasks
import datetime
import re

class AddTaskState(StatesGroup):
    title = State()
    date = State()
    time = State()
    priority = State()

def parse_date(date_str: str):
    date_str = date_str.replace("-", ".").replace(" ", ".")
    try:
        return datetime.datetime.strptime(date_str, "%d.%m.%Y").date()
    except:
        return None

def register_add_task_handlers(dp: Dispatcher):

    @dp.message(lambda m: m.text == "➕ Добавить задачу")
    async def add_task(message: types.Message, state: FSMContext):
        await state.set_state(AddTaskState.title)
        await message.answer("Введите название задачи:")

    @dp.message(AddTaskState.title)
    async def process_title(message: types.Message, state: FSMContext):
        await state.update_data(title=message.text)
        await state.set_state(AddTaskState.date)
        await message.answer("Введите дату (дд.мм.гггг):")

    @dp.message(AddTaskState.date)
    async def process_date(message: types.Message, state: FSMContext):
        date = parse_date(message.text)
        if not date:
            return await message.answer("Некорректный формат! Пример: 01.01.2025")
        await state.update_data(date=str(date))
        await state.set_state(AddTaskState.time)
        await message.answer("Введите время (чч:мм):")

    @dp.message(AddTaskState.time)
    async def process_time(message: types.Message, state: FSMContext):
        if not re.match(r"^\d{1,2}:\d{2}$", message.text):
            return await message.answer("Формат времени должен быть: 08:30")
        await state.update_data(time=message.text)
        await state.set_state(AddTaskState.priority)
        await message.answer("Выберите приоритет:", reply_markup=priority_keyboard())

    @dp.message(AddTaskState.priority)
    async def process_priority(message: types.Message, state: FSMContext):
        pri_map = {
            "🔴 Высокий": "high",
            "🟡 Средний": "medium",
            "🟢 Низкий": "low"
        }
        if message.text not in pri_map:
            return await message.answer("Выберите кнопку!")

        data = await state.get_data()
        tasks = load_tasks()

        tasks.append({
            "title": data["title"],
            "date": data["date"],
            "time": data["time"],
            "priority": pri_map[message.text],
            "notified": False
        })

        save_tasks(tasks)
        await state.clear()

        await message.answer("Задача успешно добавлена! ✅", reply_markup=main_menu())
