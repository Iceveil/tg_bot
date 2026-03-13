from telebot.types import Message
from loader import bot


@bot.message_handler(commands=["start", "main", "hello", "привет", "старт","СТАРТ"])
def bot_start(message: Message):
    bot.reply_to(message, f"Привет, {message.from_user.full_name}!")
