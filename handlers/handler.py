from loader import bot
from states.information import UserInfoState
from telebot.types import Message, CallbackQuery
from keyboards.inline.movie_search_keyboard import search_film
from api.films_api_function import *
from database.utils.functions import *
from database.database import *


@bot.message_handler(
    func=lambda message: (
            message.text.strip().lower() in ['start', 'hello', 'privet', 'старт', 'привет', 'запустить']
            or (message.text.startswith('/') and message.text[1:].lower() in ['start', 'hello', 'privet', 'старт',
                                                                              'привет', 'запустить'])
    )
)
def start_and_choice(message: Message):
    try:
        bot.send_message(message.chat.id, '<b>Привет, я бот для поиска фильмов!</b>\n', parse_mode='HTML')
        bot.set_state(message.from_user.id, UserInfoState.make_choice, message.chat.id)
        add_user(user_id=message.from_user.id, username=message.from_user.username)

        keyboard = search_film()
        if not keyboard:
            bot.send_message(message.chat.id, "Ошибка: клавиатура не загружена!")
            return

        bot.send_message(
            message.chat.id,
            '<b>Выберете действие</b>',
            reply_markup=keyboard,
            parse_mode='HTML'
        )
    except Exception as e:
        bot.send_message(message.chat.id, f"Произошла ошибка: {e}")
        print(f"[ERROR] {e}")



@bot.callback_query_handler(func=lambda call: call.data == 'search on film_name')
def callback_message(call: CallbackQuery):
    try:
        chat_id = call.message.chat.id if call.message else call.from_user.id
        bot.send_message(call.message.chat.id, 'Введите название фильма/сериала')
        bot.set_state(call.from_user.id, UserInfoState.waiting_film_name, chat_id)
        bot.answer_callback_query(call.id)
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
                photo=data[7],
            )

            # Сохраняем в историю
            film_record = add_film_history(message.from_user.id, data)

            # Проверяем, сохранилось ли
            if film_record:
                print(f"Фильм '{film_record.film_name}' сохранен (ID: {film_record.id})")

            bot.send_message(
                message.chat.id,
                f'<b>Фильм:</b> <i>{data[0]}</i>\n'
                f'<b>Описание:</b> <i>{data[1]}</i>\n'
                f'<b>Рейтинг Кинопоиск:</b> {data[2]}\n'
                f'<b>Рейтинг IMDB:</b> {data[3]}\n'
                f'<b>Год:</b> {data[4]}\n'
                f'<b>Жанр:</b> {", ".join(data[5])}\n'
                f'<b>Разрешен к просмотру с {data[6]} лет</b>',
                parse_mode='HTML'
            )
        else:
            bot.send_message(message.chat.id, 'Фильм/сериал не найден :(')
    except Exception as e:
        bot.send_message(message.chat.id, f'Ошибка при поиске: {e}')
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

@bot.callback_query_handler(func=lambda call: call.data == 'history')
def show_user_history(call: CallbackQuery):
    try:
        chat_id = int(call.message.chat.id) if call.message else int(call.from_user.id)
        history = get_history_for_user(chat_id)
        if not history:
            bot.send_message(
                call.message.chat.id,
                " У вас пока нет истории поиска"
            )
            return

        text = "\n\n<b>Ваша история поиска:</b>\n\n"

        for i, record in enumerate(history, 1):
            text += f"{i}. <b>{record.film_name}</b>\n"
            text += f"    {record.created_at.strftime('%d.%m.%Y %H:%M')}\n"
            text += f"    КП: {record.rate_kp}\n"
            text += f"    {' Просмотрено' if record.watched else ' Не просмотрено'}\n\n"

        bot.send_message(
            call.message.chat.id,
            text,
            parse_mode='HTML'
        )

        bot.answer_callback_query(call.id)

    except Exception as e:
        bot.send_message(
            call.message.chat.id,
            f"Ошибка при загрузке истории: {e}"
        )