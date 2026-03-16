from loader import bot
from states.information import UserInfoState
from telebot.types import Message
from keyboards.inline.movie_search_keyboard import search_film
from keyboards.reply.start_bot_button import start_bot
from api.films_api_function import *


@bot.message_handler(commands=['start','hello', 'privet', 'старт', 'привет', 'запустить'])
def start_command(message: Message):
    bot.send_message(message.chat.id, 'Привет, я бот для поиска фильмов!\n'
                                      'Нажми на кнопку ниже, чтобы начать!',
                     reply_markup=start_bot())
    bot.set_state(message.from_user.id, UserInfoState.started, message.chat.id)



@bot.message_handler(func=lambda message: message.text.strip() == "СТАРТ",
                   state=UserInfoState.started)
def choice(message: Message):
    bot.set_state(message.from_user.id, UserInfoState.make_choice, message.chat.id)
    bot.reply_to(message, 'Выберете действие', reply_markup=search_film())



@bot.callback_query_handler(func=lambda call: call.data == 'search on film_name', state=UserInfoState.make_choice)
def callback_message(call):
    try:
        chat_id = call.message.chat.id if call.message else call.from_user.id
        bot.send_message(call.message.chat.id, 'Введите название фильма/сериала')
        bot.set_state(call.from_user.id, UserInfoState.waiting_film_name, chat_id)
    except Exception as e:
        bot.send_message(call.from_user.id, f"Ошибка: {e}")


@bot.message_handler(state=UserInfoState.waiting_film_name)
def handle_film_name(message: Message):
    try:
        film_name = message.text.strip()
        if not film_name:
            bot.send_message(message.chat.id, 'Название не может быть пустым! Попробуйте снова!')
            return

        data = get_search_on_filmsname(film_name)
        if data:
            bot.send_photo(
                chat_id=message.chat.id,
                photo = data[7],
            )
            bot.send_message(message.chat.id, f'<b>Фильм:</b> <i>{data[0]}</i>\n<b>Описание:</b> <i>{data[1]}</i>\n'
                                              f'<b>Рейтинг Кинопоиск:</b> {data[2]}\n'
                                                   f'<b>Рейтинг IMDB:</b> {data[3]}\n<b>Год</b>: {data[4]}\n'
                                                   f'<b>Жанр:</b> { ', '.join(data[5])}\n<b>Разрешен к просмотру с {data[6]} лет</b>',
                             parse_mode='HTML')
        else:
            bot.send_message(message.chat.id, 'Фильм/сериал не найден :(')
    except Exception as e:
        bot.send_message(message.chat.id, f'Ошибка при поиске {e}')
    finally:
        bot.delete_state(message.from_user.id, message.chat.id)
    #     pass
    # elif callback.data == 'search on range':
    #     pass
    # elif callback.data == 'search with low budget':
    #     pass
    # elif callback.data == 'search with high budget':
    #     pass
    # elif callback.data == 'history':
    #     pass