import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from keyboards.menu import main_menu
from handlers.add_task import register_add_task_handlers
from handlers.delete_task import register_delete_task_handlers
from handlers.list_tasks import register_list_tasks_handlers
from utils.scheduler import scheduler_loop
from config import TOKEN, ADMIN_ID

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! Я — твой Task Manager Bot 📝\nВыбери действие:",
        reply_markup=main_menu()
    )


# Регистрируем все обработчики
register_add_task_handlers(dp)
register_delete_task_handlers(dp)
register_list_tasks_handlers(dp)


async def main():
    asyncio.create_task(scheduler_loop(bot))
    print("Bot started...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())