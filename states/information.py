from telebot.handler_backends import State, StatesGroup


class UserInfoState(StatesGroup):
    started = State()
    make_choice = State()
    waiting_film_name = State()