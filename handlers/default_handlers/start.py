from telebot.types import Message
from keyboards.reply import start_button
from loader import bot


@bot.message_handler(commands=["start", "main", "hello", "привет", "старт","СТАРТ"])
def bot_start(message: Message):
    bot.send_message(message.from_user.id, reply_markup=start_button)
    bot.reply_to(message, f"Привет, {message.from_user.full_name}!")
