from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def start_bot() -> ReplyKeyboardMarkup:
    keyboard = ReplyKeyboardMarkup(True,True)
    keyboard.add('СТАРТ')
    return keyboard