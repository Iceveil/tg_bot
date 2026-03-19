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


class SearchHistory(BaseModel):
    """Модель истории поиска фильмов\сериалов"""
    user = ForeignKeyField(User, backref='searches')
    film_name = CharField()
    description = TextField()
    rate_kp = FloatField()
    rate_imdb = FloatField()
    year_produce = IntegerField()
    genre_lst = CharField()
    agerating = CharField()
    poster_url = CharField()
    created_at = DateTimeField(default=datetime.now)
    watched = BooleanField(default=False)

def init_database():
    db.connect()
    db.create_tables([User, SearchHistory], safe = True)
    db.close()





