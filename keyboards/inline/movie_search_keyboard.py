from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

def search_film() -> InlineKeyboardMarkup:
    """Кнопка поиска фильма по названию"""
    markup = InlineKeyboardMarkup(True,True)
    markup.add(InlineKeyboardButton('Поиск фильма/сериала по названию', search_film = True, callback_data='search on filmsname'))
    markup.add(InlineKeyboardButton('Поиск фильмов/сериалов по рейтингу', search_film=True, callback_data='search on range'))
    markup.add(InlineKeyboardButton('Поиск фильмов/сериалов с низким бюджетом', search_film=True,  callback_data='search with low budget'))
    markup.add(InlineKeyboardButton('Поиск фильмов/сериалов с высоким бюджетом', search_film=True, callback_data='search with high budget'))
    markup.add(InlineKeyboardButton('История запросов и поиска', search_film=True, callback_data='history'))
    markup.add(InlineKeyboardButton('Вернуться в меню', search_film = True, callback_data='back to main'))
    return markup