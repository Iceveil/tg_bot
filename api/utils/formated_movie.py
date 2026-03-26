from typing import Dict, List
from api.films_api_function import recursive_func



def format_movie(movie_data: Dict) -> List:
    """Функция , форматирующая данные о фильме в список"""
    try:
        name = movie_data.get('name') or movie_data.get('alternativeName')
        description = movie_data.get('description') or movie_data.get('shortDescription')
        rating = movie_data.get('rating', {})
        kp_rate = rating.get('kp')
        imdb_rate = rating.get('imdb')
        year = movie_data.get('year')
        genres = ", ".join([genre.get('name') for genre in movie_data.get('genres')])
        agerating = recursive_func(movie_data, 'ageRating')
        poster_url = recursive_func(movie_data, 'url')
        return [name,description,kp_rate,imdb_rate,year,genres,agerating,poster_url]

    except Exception as e:
        print(f'Ошибка {e}')
        return []


