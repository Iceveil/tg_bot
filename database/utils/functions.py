from database.database import *
from typing import List
from datetime import datetime



def add_user(user_id: int, username: str = None) -> User:
    """Функция добавления нового пользователя в базу данных"""
    try:
        user = User.get_or_create(user_id=user_id, username=username)
        return user
    except IntegrityError as e:
        print(f'Ошибка при добавлении пользователя - {e}')
        return None


def add_film_history(user_id: int, film_data) -> SearchHistory:
    """Функция добавления найденного фильма в базу данных"""
    try:
        user = User.get(User.user_id == user_id)
        genress = [elem['name'] for elem in film_data.genres]
        genre_str = ', '.join(genress) if isinstance(genress, list) else genress

        search_film = SearchHistory.create(
            user=user,
            film_name=film_data.name,
            description=film_data.description if film_data.description else 'Описания нет',
            rate_kp=float(film_data.rating.kp),
            rate_imdb=float(film_data.rating.imdb),
            year_produce=int(film_data.year),
            genre_lst=genre_str,
            agerating=str(film_data.ageRating) if film_data.ageRating else 'Не указан',
            poster_url=film_data.poster['url'] if film_data.poster['url'] else 'Без постера',
            created_at=datetime.now(),
            watched=True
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
    try:
        if not db.is_connection_usable():  # Проверяем, что соединение активно
            db.connect()
        with db.atomic():
            users = list(User.select())
            return users
    except OperationalError as e:
        print(f"Ошибка подключения к БД: {e}")
        return []
    except Exception as e:
        print(f"Неожиданная ошибка при получении пользователей: {e}")
        return []

def get_history_for_user(user_id: int, limit: int = 10) -> List[SearchHistory]:
    """Функция возвращает историю поиска пользователя"""
    try:
        user = User.get(User.user_id == user_id)

        history = (SearchHistory
                   .select()
                   .where(SearchHistory.user == user)
                   .order_by(SearchHistory.created_at.desc())
                   .limit(limit))

        return list(history)

    except User.DoesNotExist:
        print(f"Пользователь с ID {user_id} не найден")
        return []
    except Exception as e:
        print(f"Ошибка при получении истории: {e}")
        return []

# users = get_all_users()
# for  user in users:
#     print(f'{user.user_id} {user.username} {user.created_at}')
def add_film_history_list(user_id: int, film_data: List) -> SearchHistory:
    """Функция добавления найденного фильма в базу данных"""
    try:
        user = User.get(User.user_id == user_id)
        genre_str = ', '.join(film_data[5]) if isinstance(film_data[5], list) else film_data[5]

        search_film = SearchHistory.create(
            user=user,
            film_name=film_data[0],
            description=film_data[1] if film_data[1] else 'Описания нет',
            rate_kp=float(film_data[2]),
            rate_imdb=float(film_data[3]),
            year_produce=int(film_data[4]),
            genre_lst=genre_str,
            agerating=str(film_data[6]) if film_data[6] else 'Не указан',
            poster_url=film_data[7] if film_data[7] else 'Без постера',
            created_at=datetime.now(),
            watched=True
        )
        return search_film
    except User.DoesNotExist:
        print(f'Пользователь с ID: {user_id} не найден')
        return None
    except IntegrityError as e:
        print(f'Ошибка при добавлении фильма в историю поиска {e}')
        return None
