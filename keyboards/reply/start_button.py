from telebot.types import ReplyKeyboardMarkup, KeyboardButton, Message
from loader import bot

def start_bot(message: Message) -> ReplyKeyboardMarkup:
    keyboard = ReplyKeyboardMarkup(True,True)
    keyboard.add(KeyboardButton('СТАРТ', start_bot = True))
    bot.reply_to(message, 'Для запуска бота, нажмите кнопку СТАРТ', reply_markup=keyboard)
    return keyboard