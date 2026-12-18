import asyncio
import logging
from handlers import commands, echo, fsm_add_products, fsm
from config import bot, dp
from database import db
from aiogram.types import BotCommand

async def set_commands():
    commands = [
        BotCommand(command='start', description='Старт бота'),
        BotCommand(command='mem', description='Отправка фото'),
        BotCommand(command='add_product', description='Заполнение товара'),
        BotCommand(command='products', description='Просмотр товара')
        BotCommand(command='form', description='Анкета'),
    ]
    await bot.set_my_commands(commands)

async def on_startup():
    await db.init_db()
    await set_commands()
    await bot.send_message(chat_id=995712956, text='Бот включен!')

dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm.router)
dp.include_router(router=fsm_add_products.router_fsm)

# Эхо
dp.include_router(router=echo.router_echo)


dp.startup.register(on_startup)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))