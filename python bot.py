from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Xin chào! Tôi là bot của Minh 🤖")

app = ApplicationBuilder().token("8277233043:AAGcXDsizEcNbJ2-mQL7isB9f-ifJTEcDKU").build()
app.add_handler(CommandHandler("start", start))
app.run_polling()
