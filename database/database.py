from peewee import *
from datetime import datetime
from config_data.config import DATABASE


if DATABASE['engine'] == 'sqlite':
    db = SqliteDatabase(DATABASE['name'])

class BaseModel(Model):
    """Базовая модель для всех моделей"""
    class Meta:
        database = db

class User(BaseModel):
    """Модель пользователя"""
    user_id = BigIntegerField(unique=True)
    username = CharField(null=True)
    created_at = DateTimeField(default=datetime.now)


class SearchHistory:
    """Модель истории поиска фильмов\сериалов"""

    user = ForeignKeyField(User, backref='searches')
    command = CharField()
    search_params = TextField()
    movie_id = IntegerField()
    movie_title = CharField()
    movie_description = TextField()
    rating = FloatField()
    year = IntegerField()
    genre = CharField()
    age_rating = CharField(null=True)
    poster_url = CharField()
    watched = BooleanField(default=False)
    created_at = DateTimeField(default=datetime.now)

def init_database():
    db.connect()
    db.create_tables([User, SearchHistory], safe = True)
    db.close()


