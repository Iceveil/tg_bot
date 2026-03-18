from database.database import *
from typing import List
from datetime import datetime


def add_user(user_id: int, username: str = None) -> User:
    """Функция добавления нового пользователя в базу данных"""
    try:
        user = User.create(user_id=user_id, username=username)
        return user
    except IntegrityError as e:
        print(f'Ошибка при добавлении пользователя - {e}')
        return None

def add_film_history(user_id: int,film_data: List) -> SearchHistory:
    """Функция добавления найденного фильма в базу данных"""
    try:
        user = User.get(User.user_id == user_id)
        search_film = SearchHistory.create(
        user = user,
        film_name = film_data[0],
        description = film_data[1],
        rate_kp = float(film_data[2]),
        rate_imdb = float(film_data[3]),
        year_produce = int(film_data[4]),
        genre_lst = film_data[5],
        agerating = film_data[6],
        poster_url = film_data[7],
        created_at = datetime.now(),
        watched = True
        )
        return search_film
    except User.DoesNotExist:
        print(f'Пользователь с ID: {user_id} не найден')
        return None
    except IntegrityError as e:
        print(f'Ошибка при добавлении фильма в историю поиска {e}')
        return None

def get_all_users() -> List[User]:
    """Функция получения всех пользователей"""
    return list(User.select())

def get_history_for_user(user_id: int) -> List[SearchHistory]:
    """Функция возвращающая историю поиска пользователя"""
    user = User.get(User.user_id == user_id)
    return list(SearchHistory.select().where(SearchHistory.user == user))