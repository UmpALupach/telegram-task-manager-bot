from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="➕ Добавить задачу")],
            [KeyboardButton(text="📋 Список задач")],
            [KeyboardButton(text="🗑 Удалить задачу")],
            [KeyboardButton(text="🧹 Очистить все задачи")],
        ],
        resize_keyboard=True
    )


def priority_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🔴 Высокий")],
            [KeyboardButton(text="🟠 Средний")],
            [KeyboardButton(text="🟢 Низкий")],
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )