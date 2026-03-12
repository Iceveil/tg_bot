from telebot.types import ReplyKeyboardMarkup, KeyboardButton
from handlers import default_handlers


def request_contact() -> ReplyKeyboardMarkup:
    keyboard = ReplyKeyboardMarkup(True,True)
    keyboard.add(KeyboardButton('Отправить контакт', request_contact=True))
    return keyboard