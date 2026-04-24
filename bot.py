import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher, types
from aiogram.enums import ParseMode
from aiogram.filters import Command
from aiogram.client.default import DefaultBotProperties

# ========== НАСТРОЙКИ ==========
BOT_TOKEN = "ВАШ_ТОКЕН_БОТА"  # Замените на реальный токен от @BotFather

# ========== ИНИЦИАЛИЗАЦИЯ ==========
bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)
dp = Dispatcher()

# ========== КОМАНДА /start ==========
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        f"🍎 <b>Здравствуйте, {message.from_user.first_name}!</b>\n\n"
        "Я — бот магазина <b>«Фрукты & Овощи | Облачная 51»</b>.\n\n"
        "📍 <b>Наш адрес:</b> ул. Облачная, 51, Новосибирск\n"
        "📞 <b>Телефон:</b> +7 913 004 1112\n"
        "🚚 <b>Доставка:</b> бесплатно по Октябрьскому району\n\n"
        "Я буду присылать вам уведомления о новых заказах и сообщениях с сайта.",
        parse_mode=ParseMode.HTML
    )

# ========== ОБРАБОТКА ЗАКАЗОВ И СООБЩЕНИЙ ==========
@dp.message()
async def handle_all_messages(message: types.Message):
    """
    Этот обработчик принимает ВСЕ сообщения, которые приходят боту.
    Сюда будут попадать:
    - Заказы с сайта (отправленные через fetch)
    - Сообщения из чата с сайта
    - Любые другие сообщения
    """
    # Просто пересылаем сообщение обратно (для проверки)
    # В реальности бот просто хранит сообщения, а вы их видите в Telegram
    await message.answer(
        "✅ <b>Сообщение получено!</b>\n\n"
        "Я — бот для приёма заказов. Ваше сообщение сохранено.\n"
        "С вами свяжутся в ближайшее время.",
        parse_mode=ParseMode.HTML
    )

# ========== ЗАПУСК ==========
async def main():
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())