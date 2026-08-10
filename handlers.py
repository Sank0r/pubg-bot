from config import bot
from keyboards import main_menu
from messages import WELCOME, SLOTS, PRICE_TEXT, CONTACT


def register_handlers():

    @bot.message_handler(commands=["start"])
    def start(message):
        bot.send_message(
            message.chat.id,
            WELCOME,
            parse_mode="Markdown",
            reply_markup=main_menu(),
        )

    @bot.message_handler(
        func=lambda m: m.text == "📊 Свободные слоты"
    )
    def show_slots(message):
        bot.send_message(message.chat.id, SLOTS)

    @bot.message_handler(func=lambda m: m.text == "💰 Прайс")
    def show_price(message):
        bot.send_message(
            message.chat.id, PRICE_TEXT, parse_mode="Markdown"
        )

    @bot.message_handler(
        func=lambda m: m.text == "📩 Связаться"
    )
    def show_contact(message):
        bot.send_message(message.chat.id, CONTACT)

    @bot.message_handler(func=lambda m: True)
    def fallback(message):
        bot.send_message(
            message.chat.id,
            "Выбери действие на клавиатуре 👇",
            reply_markup=main_menu(),
        )