from telebot.types import ReplyKeyboardMarkup, KeyboardButton
from handlers import default_handlers


def start_bot() -> ReplyKeyboardMarkup:
    keyboard = ReplyKeyboardMarkup(True,True)
    keyboard.add(KeyboardButton('СТАРТ', start_bot=True))
    return keyboard