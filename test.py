from database.database import *
from typing import List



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

users = get_all_users()
for user in users:
    print(f'ID: {user.user_id}, Username: {user.username}, Created at: {user.created_at}')