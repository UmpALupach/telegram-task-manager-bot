from aiogram import types
from keyboards.menu import main_menu
from utils.storage import load_tasks

def register_list_tasks_handlers(dp):

    @dp.message(lambda m: m.text == "📋 Список задач")
    async def show_tasks(message: types.Message):
        tasks = load_tasks()

        if not tasks:
            return await message.answer("Список задач пуст.", reply_markup=main_menu())

        text = "📋 <b>Ваши задачи:</b>\n\n"
        for i, t in enumerate(tasks, start=1):
            pri = {
                "high": "🔴",
                "medium": "🟡",
                "low": "🟢"
            }[t["priority"]]

            text += f"{i}. {pri} <b>{t['title']}</b>\n📅 {t['date']} ⏰ {t['time']}\n\n"

        await message.answer(text, reply_markup=main_menu(), parse_mode="HTML")
