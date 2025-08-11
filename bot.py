import os
import requests
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    Defaults,
)

# Thay trực tiếp token bot của bạn vào đây
TOKEN = "8277233043:AAGcXDsizEcNbJ2-mQL7isB9f-ifJTEcDKU"

# Lấy OpenWeather API key từ biến môi trường hoặc gán trực tiếp vào đây
WEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "YOUR_OPENWEATHER_API_KEY")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Xử lý lệnh /start"""
    await update.message.reply_text(
        "Xin chào! Mình là WeatherBot.\n"
        "Gõ /help để xem các lệnh hỗ trợ."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Xử lý lệnh /help"""
    await update.message.reply_text(
        "📖 Các lệnh có thể dùng:\n"
        "/start – Bắt đầu tương tác với bot\n"
        "/help – Xem hướng dẫn sử dụng\n"
        "/info – Thông tin về bot\n"
        "/weather <thành phố> – Xem thời tiết hiện tại"
    )

async def info_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Xử lý lệnh /info"""
    await update.message.reply_text(
        "🤖 WeatherBot v1.0\n"
        "Giúp bạn tra cứu thời tiết nhanh chóng."
    )

async def weather_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Xử lý lệnh /weather"""
    if not context.args:
        return await update.message.reply_text(
            "Vui lòng nhập tên thành phố, ví dụ: /weather Ha Noi"
        )

    city = " ".join(context.args).strip()
    url = (
        f"http://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=vi"
    )
    resp = requests.get(url).json()

    if resp.get("cod") != 200:
        return await update.message.reply_text(
            f"Không tìm thấy thông tin thời tiết cho: {city.title()}"
        )

    weather = resp["weather"][0]["description"].title()
    temp = resp["main"]["temp"]
    feels_like = resp["main"]["feels_like"]
    humidity = resp["main"]["humidity"]

    await update.message.reply_text(
        f"🌤 Thời tiết ở {city.title()}:\n"
        f"- Mô tả: {weather}\n"
        f"- Nhiệt độ: {temp}°C (Cảm giác: {feels_like}°C)\n"
        f"- Độ ẩm: {humidity}%"
    )

def main():
    defaults = Defaults(parse_mode="HTML")
    app = ApplicationBuilder() \
        .token(TOKEN) \
        .defaults(defaults) \
        .build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("info", info_command))
    app.add_handler(CommandHandler("weather", weather_command))

    print("Bot đang chạy... Nhấn Ctrl+C để dừng.")
    app.run_polling()

if __name__ == "__main__":
    main()
