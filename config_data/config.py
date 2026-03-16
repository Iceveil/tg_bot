from dotenv import load_dotenv, find_dotenv
import os


load_dotenv()
API_KEY = os.getenv("API_KEY")
BOT_TOKEN = os.getenv("BOT_TOKEN")
BASE_URL = 'https://api.poiskkino.dev'

if not find_dotenv():
    exit("Переменные окружения не загружены т.к отсутствует файл .env")
else:
    load_dotenv()


DATE_FORMAT = "%d.%m.%Y"

DATABASE = {
    'name': 'movie_bot.db',
    'engine': 'sqlite',
}

