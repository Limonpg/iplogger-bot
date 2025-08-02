import logging
import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8302358954:AAGhTebj260-Na1GwSYNUSbckP-zYFeB-Jg"
YOUR_NOTIFY_ID = 123456789  # Встав свій Telegram ID (дізнатися через @userinfobot)

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("Отримати посилання", callback_data="getlink")]]
    await update.message.reply_text(
        "Привіт! Я можу згенерувати посилання для отримання інформації про відвідувача.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "getlink":
        api = "https://iplogger.org/create"
        resp = requests.post(api, data={"url": "https://google.com"}).json()
        short_link = resp.get("shortlink")

        if short_link:
            await query.message.reply_text(
                f"Твоє посилання:\n{short_link}\n"
                "Надішли його людині і чекай перехід."
            )
        else:
            await query.message.reply_text("Помилка генерації посилання.")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_handler))

app.run_polling()
