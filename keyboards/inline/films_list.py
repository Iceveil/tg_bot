from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

MOVIES_PER_PAGE = 10
TOTAL_PAGES = 25

def films_keyboard(page: int, movies: list) -> InlineKeyboardMarkup:
    keyboard = InlineKeyboardMarkup(row_width=2)
    start_idx = page * MOVIES_PER_PAGE
    end_idx = start_idx + MOVIES_PER_PAGE
    current_movies = movies[start_idx:end_idx]

    for i, movie in enumerate(current_movies):

        if movie.get('alternativeName'):
            movie_name = movie.get('alternativeName', movie['alternativeName'])
        else:
            movie_name = movie['name']

        callback_data = f'movie_{start_idx + i}'
        button = InlineKeyboardButton(
            text=movie_name,
            callback_data=callback_data
        )
        keyboard.add(button)


    nav_buttons = []
    if page > 0:
        nav_buttons.append(InlineKeyboardButton("⬅️ Назад", callback_data=f"page_{page - 1}"))
    if page < TOTAL_PAGES - 1:
        nav_buttons.append(InlineKeyboardButton("Вперёд ➡️", callback_data=f"page_{page + 1}"))

    if nav_buttons:
        keyboard.add(*nav_buttons)

    return keyboard

