from loader import bot
from states.information import UserInfoState
from telebot.types import Message
from keyboards.inline.movie_search_keyboard import search_film
from keyboards.reply.start_bot_button import start_bot
from api.films_api_function import *


@bot.message_handler(commands=['start','hello', 'privet', 'старт', 'привет', 'запустить'])
@bot.message_handler(func=lambda message: message.text == "Старт")
def start_command(message: Message):
    bot.send_message(message.chat.id, 'Привет, я бот для поиска фильмов!\n'
                                      'Нажми на кнопку ниже, чтобы начать!',
                     reply_markup=start_bot)
    bot.set_state(message.from_user.id, UserInfoState.started, message.chat.id)


@bot.message_handler(func=lambda message: True,
                   state=None)
def block_before_start(message: Message):
    bot.send_message(
        message.chat.id,
        "Чтобы начать работу, нажмите /start или кнопку «Начать» ниже.",
        reply_markup=None
    )



@bot.message_handler(func=lambda message: message.text == "Выберете действие",
                   state=UserInfoState.started)
def choice(message: Message):
    bot.reply_to(message, 'Выберете действие', reply_markup=search_film())
    bot.set_state(message.from_user.id, UserInfoState.make_choice, message.chat.id)



@bot.callback_query_handler(func=lambda call: call.data == 'search on filmsname', state=UserInfoState.make_choice)
def callback_message(call):
        film = bot.send_message(call.message.chat.id, 'Введите название фильма/сериала')
        data = get_search_on_filmsname(film)
        if data:
            bot.send_photo(
                chat_id=call.chat.id,
                photo = data[7],
            )
            bot.send_message(call.chat.id, f'Фильм: {data[0]}\nОписание: {data[1]}\nРейтинг Кинопоиск: {data[2]}\n'
                                                   f'Рейтинг IMDB{data[3]}\nГод: {data[4]}\n'
                                                   f'Жанр: { ','.join(data[5])}\nРазрешен к просмотру с {data[6]} лет')
        else:
            bot.send_message(call.chat.id, 'Фильм/сериал не найден :(')
    #     pass
    # elif callback.data == 'search on range':
    #     pass
    # elif callback.data == 'search with low budget':
    #     pass
    # elif callback.data == 'search with high budget':
    #     pass
    # elif callback.data == 'history':
    #     pass