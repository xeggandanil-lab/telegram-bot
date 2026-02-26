from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
import time

TOKEN = "8606837573:AAHChxYJ-pDgEENRb7Wce9f5m4kaROO39Ys"

PHOTO_URL = "https://i.ibb.co/S466K0H7/ksenia102.jpg"

# Время последнего срабатывания
last_trigger_time = 0

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global last_trigger_time

    if update.message and update.message.text:
        text = update.message.text.strip().lower()

        # Проверяем точное совпадение
        if text == "ксюша":
            current_time = time.time()

            # Проверяем прошло ли 30 секунд
            if current_time - last_trigger_time >= 30:
                last_trigger_time = current_time
                await update.message.reply_photo(photo=PHOTO_URL)

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(
    MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message)
)

app.run_polling()
