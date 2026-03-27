from loader import bot
from states.information import UserInfoState
from telebot.types import Message, CallbackQuery
from keyboards.inline.movie_search_keyboard import search_film
from api.films_api_function import *
from database.utils.functions import *
from keyboards.inline.films_list import films_keyboard
from api.utils.formated_movie import format_movie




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
        photo = data.poster.get('url') if data.poster.get('url') else data.poster.get('previewUrl')
        if data:
            bot.send_photo(
                chat_id=message.chat.id,
                photo=photo,
            )

            genres = [elem['name'] for elem in data.genres ]

            bot.send_message(
                message.chat.id,
                f'<b>Фильм:</b> <i>{data.name}</i>\n'
                f'<b>Описание:</b> <i>{data.description}</i>\n'
                f'<b>Рейтинг Кинопоиск:</b> {data.rating.kp}\n'
                f'<b>Рейтинг IMDB:</b> {data.rating.imdb}\n'
                f'<b>Год:</b> {data.year}\n'
                f'<b>Жанр:</b> {", ".join(genres)}\n'
                f'<b>Разрешен к просмотру с {data.ageRating} лет</b>',
                parse_mode='HTML'
            )

            # Сохраняем в историю
            film_record = add_film_history(message.from_user.id, data)

            # Проверяем, сохранилось ли
            if film_record:
                print(f"Фильм '{film_record.film_name}' сохранен (ID: {film_record.id})")

        else:
            bot.send_message(message.chat.id, 'Фильм/сериал не найден :(')
    except Exception as e:
        bot.send_message(message.chat.id, f'Ошибка при поиске: {e}')
    finally:
        bot.delete_state(message.from_user.id, message.chat.id)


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


@bot.callback_query_handler(func=lambda call: call.data == 'search on range')
def callback_message_2(call: CallbackQuery):
    try:
        chat_id = call.message.chat.id if call.message else call.from_user.id
        bot.send_message(call.message.chat.id, 'Введите границы рейтинга через дефис\nПример: 8-10')
        bot.set_state(call.from_user.id, UserInfoState.waiting_film_range, chat_id)
        bot.answer_callback_query(call.id)
    except Exception as e:
        bot.send_message(call.from_user.id, f"Ошибка: {e}")

@bot.message_handler(state=UserInfoState.waiting_film_range)
def handle_film_range(message: Message):
    """Запрашивает у пользователя рейтинг через дефис и выдает список с фильмами"""
    try:
        film_range = message.text.strip().split('-')
        if not film_range:
            bot.send_message(message.chat.id, 'Название должно содержать две цифры через дефис!')
            return

        min_rating = film_range[0]
        max_rating = film_range[1]
        try:
            min_rating = float(min_rating)
            max_rating = float(max_rating)
        except ValueError:
            bot.send_message(message.chat.id, 'Рейтинг должен быть числом!')
            return

        data = search_movie_by_rating(min_rating, max_rating)
        page = int(data.get('page',1)-1)
        keyboard = films_keyboard(page, data['docs'])

        bot.add_data(
            message.from_user.id,
            message.chat.id,
            last_search_params = {'min_rating': min_rating, 'max_rating': max_rating},
            last_search_results = data
             )

        bot.send_message(
            message.chat.id,
            f'<b>Список фильмов. Страница: {page}</b>',
            reply_markup=keyboard,
            parse_mode='HTML'
            )

    except Exception as e:
        print(f'Непредвиденная ошибка {e}')
        bot.delete_state(message.from_user.id, message.chat.id)



@bot.callback_query_handler(func=lambda call: call.data.startswith('movie_'))
def handle_movie_selection(call):
    """Обрабатывает нажатие на кнопку с фильмом"""
    try:
        movie_id = int(call.data.split('_')[1])
        user_id = call.from_user.id
        chat_id = call.message.chat.id

        retieved_data = bot.retrieve_data(user_id, chat_id)
        last_search_results = retieved_data.data.get('last_search_results')
        movie_data = last_search_results['docs']

        selected_movie = None
        for index,movie in enumerate(movie_data):
            if index == movie_id:
                selected_movie = movie
                break

        if not selected_movie:
            bot.answer_callback_query(call.id, 'Фильм не найден.', show_alert=True)
            return

        movie_info = format_movie(selected_movie)

        film_record = add_film_history_list(call.from_user.id, movie_info)

        if film_record:
            print(f"Фильм '{film_record.film_name}' сохранен (ID: {film_record.id})")

        if movie_info[7]:
            bot.send_photo(
                chat_id=call.message.chat.id,
                photo=movie_info[7],
                parse_mode='HTML'
                )


        bot.send_message(
            call.message.chat.id,
            f'<b>Фильм:</b> <i>{movie_info[0]}</i>\n'
            f'<b>Описание:</b> <i>{movie_info[1]}</i>\n'
            f'<b>Рейтинг Кинопоиск:</b> {movie_info[2]}\n'
            f'<b>Рейтинг IMDB:</b> {movie_info[3]}\n'
            f'<b>Год:</b> {movie_info[4]}\n'
            f'<b>Жанр:</b> {"".join(movie_info[5])}\n'
            f'<b>Разрешен к просмотру с {movie_info[6]} лет</b>',
            parse_mode='HTML'
        )

        bot.answer_callback_query(call.id)

    except Exception as e:
        print(f'Ошибка при обработке выбора фильма: {e}')
        bot.answer_callback_query(call.id, 'Произошла ошибка при получении информации о фильме.', show_alert=True)


@bot.callback_query_handler(func=lambda call: call.data.startswith('page_'))
def handle_page_navigation(call):
    """Обработка переключения страниц"""
    try:
        user_id = call.from_user.id
        chat_id = call.message.chat.id
        page = int(call.data.split('_')[1])

        with bot.retrieve_data(user_id, chat_id) as user_data:
            movie_data = user_data['last_search_results']['docs']


            keyboard = films_keyboard(page, movie_data)

            bot.edit_message_reply_markup(
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                reply_markup=keyboard
            )
            bot.answer_callback_query(call.id)

    except Exception as e:
        print(f'Ошибка при переключении страницы: {e}')
        bot.answer_callback_query(call.id, 'Произошла ошибка при переключении страницы.', show_alert=True)


@bot.callback_query_handler(func=lambda call: call.data == 'search with low budget')
def callback_message_3(call: CallbackQuery):

    try:
        chat_id = call.message.chat.id if call.message else call.from_user.id
        bot.send_message(chat_id, 'Ищу фильмы с низким бюджетом...')
        bot.set_state(call.from_user.id, UserInfoState.waiting_low_budget_films, chat_id)
        bot.answer_callback_query(call.id)

        handle_films_low_budget(call, chat_id)
    except Exception as e:
        bot.send_message(call.from_user.id, f"Ошибка: {e}")



@bot.message_handler(state=UserInfoState.waiting_low_budget_films)
def handle_films_low_budget(call: CallbackQuery, chat_id: int):
    """Запрашивает у пользователя рейтинг через дефис и выдает список с фильмами"""
    try:

        data = search_movie_by_low_budget()
        page = int(data.get('page',1)-1)
        keyboard = films_keyboard(page, data['docs'])

        bot.add_data(
            chat_id,
            last_search_results = data
             )

        bot.send_message(
            chat_id,
            f'<b>Список фильмов. Страница: {page}</b>',
            reply_markup=keyboard,
            parse_mode='HTML'
            )

    except Exception as e:
        print(f'Непредвиденная ошибка {e}')
        bot.delete_state(call.from_user.id, chat_id)


@bot.callback_query_handler(func=lambda call: call.data == 'search with high budget')
def callback_message_4(call: CallbackQuery):

    try:
        chat_id = call.message.chat.id if call.message else call.from_user.id
        bot.send_message(chat_id, 'Ищу фильмы с большим бюджетом...')
        bot.set_state(call.from_user.id, UserInfoState.waiting_high_budget_films, chat_id)
        bot.answer_callback_query(call.id)

        handle_films_high_budget(call, chat_id)
    except Exception as e:
        bot.send_message(call.from_user.id, f"Ошибка: {e}")



@bot.message_handler(state=UserInfoState.waiting_high_budget_films)
def handle_films_high_budget(call: CallbackQuery, chat_id: int):
    """Запрашивает у пользователя рейтинг через дефис и выдает список с фильмами"""
    try:

        data = search_movie_by_high_budget()
        page = int(data.get('page',1)-1)
        keyboard = films_keyboard(page, data['docs'])

        bot.add_data(
            chat_id,
            last_search_results = data
             )

        bot.send_message(
            chat_id,
            f'<b>Список фильмов. Страница: {page}</b>',
            reply_markup=keyboard,
            parse_mode='HTML'
            )

    except Exception as e:
        print(f'Непредвиденная ошибка {e}')
        bot.delete_state(call.from_user.id, chat_id)