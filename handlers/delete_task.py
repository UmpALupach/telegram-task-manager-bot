from aiogram import types
from keyboards.menu import main_menu
from utils.storage import load_tasks, save_tasks


def register_delete_task_handlers(dp):

    # ❌ Удалить задачу
    @dp.message(lambda m: m.text == "❌ Удалить задачу")
    async def ask_delete(message: types.Message):
        tasks = load_tasks()

        if not tasks:
            return await message.answer(
                "Список задач пуст.",
                reply_markup=main_menu()
            )

        text = "Введите номер задачи, которую хотите удалить:"
        await message.answer(text)

    # 🧹 Удалить ВСЕ задачи
    @dp.message(lambda m: m.text == "🔥 Удалить все задачи")
    async def delete_all_tasks(message: types.Message):
        save_tasks([])  # очищаем список
        await message.answer(
            "Все задачи успешно удалены! 🧹",
            reply_markup=main_menu()
        )

    # ❌ Удалить по номеру (только если текст — число И НЕ команда)
    @dp.message(lambda m: m.text.isdigit() and m.text not in ["🔥 Удалить все задачи"])
    async def delete_selected_task(message: types.Message):
        num = int(message.text)
        tasks = load_tasks()

        if not tasks:
            return await message.answer(
                "Список задач пуст.",
                reply_markup=main_menu()
            )

        if num < 1 or num > len(tasks):
            return await message.answer("Неверный номер задачи!")

        tasks.pop(num - 1)
        save_tasks(tasks)

        await message.answer(
            "Задача удалена! ✔️",
            reply_markup=main_menu()
        )