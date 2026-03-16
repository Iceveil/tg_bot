from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def start_bot() -> ReplyKeyboardMarkup:
    reply_keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    reply_keyboard.row('СТАРТ')
    return reply_keyboard