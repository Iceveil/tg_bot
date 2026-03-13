from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

def search_film() -> InlineKeyboardMarkup:
    """Кнопка поиска фильма по названию"""
    markup = InlineKeyboardMarkup(True,True)
    markup.add(InlineKeyboardButton('Поиск фильма/сериала по названию', search_film = True))
    markup.add(InlineKeyboardButton('Поиск фильмов/сериалов по рейтингу', search_film=True))
    markup.add(InlineKeyboardButton('Поиск фильмов/сериалов с низким бюджетом', search_film=True))
    markup.add(InlineKeyboardButton('Поиск фильмов/сериалов с высоким бюджетом', search_film=True))
    markup.add(InlineKeyboardButton('История запросов и поиска', search_film=True))
    return markup