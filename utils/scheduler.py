import asyncio
import datetime
from utils.storage import load_tasks, save_tasks
from config import ADMIN_ID

async def scheduler_loop(bot):
    while True:
        tasks = load_tasks()
        now = datetime.datetime.now()

        changed = False

        for task in tasks:
            if task["notified"]:
                continue

            dt = datetime.datetime.strptime(
                task["date"] + " " + task["time"],
                "%Y-%m-%d %H:%M"
            )

            notify_time = dt - datetime.timedelta(minutes=30)

            if now >= notify_time:
                await bot.send_message(
                    ADMIN_ID,
                    f"⏰ Напоминание!\n*{task['title']}*\nСтарт через 30 минут!",
                    parse_mode="Markdown"
                )
                task["notified"] = True
                changed = True

        if changed:
            save_tasks(tasks)

        await asyncio.sleep(30)
