from config import bot
from handlers import register_handlers

register_handlers()

print("✅ Бот запущен!")
bot.infinity_polling()