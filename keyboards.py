from telebot import types

def main_menu():
    markup = types.ReplyKeyboardMarkup(
        resize_keyboard=True, row_width=1
    )
    markup.add("📊 Свободные слоты", "💰 Прайс", "📩 Связаться")
    return markup