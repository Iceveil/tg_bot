from telebot.handler_backends import State, StatesGroup


class UserInfoState(StatesGroup):
    make_choice = State()
    waiting_film_name = State()
    waiting_film_range = State()
    waiting_low_budget_films = State()
    waiting_high_budget_films = State()