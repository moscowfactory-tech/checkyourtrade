#!/usr/bin/env python3
import os
import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Токен и URL
TOKEN = os.environ.get("BOT_TOKEN")
# Используем GitHub Pages (уже опубликовано)
WEB_APP_URL = os.environ.get("WEB_APP_URL", "https://moscowfactory-tech.github.io/checkyourtrade/")
WEB_APP_VERSION = os.environ.get("WEB_APP_VERSION", "vtrade")
# WEB_APP_URL = "http://localhost:8000"  # Для локального тестирования

def build_web_app_url() -> str:
    url = WEB_APP_URL
    if not url:
        return ""
    separator = "&" if "?" in url else "?"
    return f"{url}{separator}v={WEB_APP_VERSION}"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /start"""
    web_app_url = build_web_app_url()
    keyboard = [[InlineKeyboardButton("Открыть V Trade", web_app=WebAppInfo(url=web_app_url))]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "Привет! Теперь ты можешь торговать системно:",
        reply_markup=reply_markup
    )

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик ошибок"""
    logger.error(f"Произошла ошибка: {context.error}")

def main() -> None:
    """Запуск бота"""
    print("Запуск бота...")

    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not set")
    
    # Создаем приложение
    app = Application.builder().token(TOKEN).build()
    
    # Добавляем обработчики
    app.add_handler(CommandHandler("start", start))
    app.add_error_handler(error_handler)
    
    # Запускаем бота
    print("Бот запущен! Нажмите Ctrl+C для остановки.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
