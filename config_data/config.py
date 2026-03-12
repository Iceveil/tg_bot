from dotenv import load_dotenv, find_dotenv
import os
from peewee import AutoField, ForeignKeyField, DateField, BooleanField

load_dotenv()
API_KEY = os.getenv("API_KEY")
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not find_dotenv():
    exit("Переменные окружения не загружены т.к отсутствует файл .env")
else:
    load_dotenv()



DEFAULT_COMMANDS = (
    ("start", "Запустить бота"),
    ("help", "Вывести справку"
     "survey", "Опрос"),
    ('new_task', 'создать задачу'),
    ('tasks', 'последние 10 задач'),
    ('today','задачи на сегодня')
)

DATE_FORMAT = "%d.%m.%Y"

