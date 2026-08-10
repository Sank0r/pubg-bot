import os
import telebot

BOT_TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

TABLE_LINK = "https://docs.google.com/spreadsheets/d/1MoHDrLi9m2YsSvZi6jTZT10eqqxljBIxvbLNn3TtHuU/edit?usp=sharing"
OWNER_NICK = "sankor89"

PRICES = {
    "calib": "1000 ₽",
    "rating_100": "500 ₽",
    "rating_200": "228 ₽",
    "events": "договорная",
}