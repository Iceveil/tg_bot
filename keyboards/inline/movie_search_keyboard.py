from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

def search_film() -> InlineKeyboardMarkup:
    """Кнопка поиска фильма по названию"""
    markup = InlineKeyboardMarkup()
    markup.row(InlineKeyboardButton('Поиск фильма/сериала по названию',  callback_data='search on film_name'))
    markup.row(InlineKeyboardButton('Поиск фильмов/сериалов по рейтингу',  callback_data='search on range'))
    markup.row(InlineKeyboardButton('Поиск фильмов/сериалов с низким бюджетом',   callback_data='search with low budget'))
    markup.row(InlineKeyboardButton('Поиск фильмов/сериалов с высоким бюджетом',  callback_data='search with high budget'))
    markup.row(InlineKeyboardButton('История запросов и поиска',  callback_data='history'))
    markup.row(InlineKeyboardButton('Вернуться в меню',  callback_data='back to main'))
    return markup