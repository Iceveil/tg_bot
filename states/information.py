from telebot.handler_backends import State, StatesGroup


class UserInfoState(StatesGroup):
    make_choice = State()
    waiting_film_name = State()
    waiting_film_range = State()