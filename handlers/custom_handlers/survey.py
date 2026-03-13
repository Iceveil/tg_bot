from api.films_api_function import get_search_on_filmsname
from keyboards.reply.contact import request_contact
from loader import bot
from states.contact_information import UserInfoState
from telebot.types import Message
from keyboards.inline import movie_search_keyboard
from api import *

@bot.message_handler(commands=['survey'], state=None)
def survey(message: Message) -> None:
    bot.set_state(message.from_user.id, UserInfoState.name, message.chat.id)
    bot.send_message(message.from_user.id, f'Привет, {message.from_user.username}. Введи своё имя ')

@bot.message_handler(state = UserInfoState.name)
def get_name(message: Message) -> None:
    if message.text.isalpha():
        bot.send_message(message.from_user.id, "Спасибо, записал. Введите свой возраст")
        bot.set_state(message.from_user.id, UserInfoState.age, message.chat.id)

        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['name'] = message.text
    else:
        bot.send_message(message.from_user.id, "Имя не может содержать цифры")


@bot.message_handler(state = UserInfoState.age)
def get_age(message: Message) -> None:
    if message.text.isdigit() and  0 <= int(message.text) <= 150:
        bot.send_message(message.from_user.id, "Спасибо, записал. Введите свою страну")
        bot.set_state(message.from_user.id, UserInfoState.country, message.chat.id)

        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['age'] = message.text

    else:
        bot.send_message(message.from_user.id, "Возраст должен быть цифрой от 0 до 150 лет")

@bot.message_handler(state = UserInfoState.country)
def get_country(message: Message) -> None:
    bot.send_message(message.from_user.id, "Спасибо, записал. Введите город")
    bot.set_state(message.from_user.id, UserInfoState.city, message.chat.id)

    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['country'] = message.text

@bot.message_handler(state = UserInfoState.city)
def get_city(message: Message) -> None:
    bot.send_message(message.from_user.id, "Спасибо, записал. Отправь свой номер , нажав на кнопку",
                     reply_markup=request_contact())
    bot.set_state(message.from_user.id, UserInfoState.phone_number, message.chat.id)

    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['city'] = message.text

@bot.message_handler(content_types=['text', 'contact'], state = UserInfoState.phone_number)
def get_contact(message: Message) -> None:
    if message.content_type == 'contact':
        with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['phone_number'] = message.contact.phone_number

        text = (f'Спасибо за предоставленную информацию, она нужна для статистики!\n'
                f'Ваши данные:\n'
                f'Имя : {data['name']}\nВозраст: {data['age']}\nСтрана: {data['country']}\nГород: {data['city']}'
                f'\nНомер телефона: {data['phone_number']}')
        bot.send_message(message.from_user.id, text)
    else:
        bot.send_message(message.from_user.id, 'Чтобы отправить контактную информацию, нажми кнопку')
    bot.delete_state(message.from_user.id, message.chat.id)


@bot.message_handler(commands=['cancel'])
def cancel_survey(message: Message):
    bot.delete_state(message.from_user.id, message.chat.id)
    bot.send_message(message.from_user.id, "Опрос отменён.")



@bot.message_handler(content_types=None, state=UserInfoState.make_choice)
def choice(message: Message) -> None:
    bot.reply_to(message, 'Выберете действие', reply_markup=movie_search_keyboard)

@bot.callback_query_handler(func=lambda callback: True)
def callback_message(callback, message):
    if callback.data == 'search on filmsname':
        film = bot.send_message(message.from_user.id, 'Введите название фильма/сериала')
        otvet = get_search_on_filmsname(film)
        if otvet:
            bot.send_photo(
                chat_id=message.chat.id,
                photo = otvet[7],
            )
            bot.send_message(message.from_user.id, f'Фильм: {otvet[0]}\nОписание: {otvet[1]}\nРейтинг Кинопоиск: {otvet[2]}\n'
                                                   f'Рейтинг IMDB{otvet[3]}\nГод: {otvet[4]}\n'
                                                   f'Жанр: { ','.join(otvet[5])}\nРазрешен к просмотру с {otvet[6]} лет')
        pass
    elif callback.data == 'search on range':
        pass
    elif callback.data == 'search with low budget':
        pass
    elif callback.data == 'search with high budget':
        pass
    elif callback.data == 'history':
        pass