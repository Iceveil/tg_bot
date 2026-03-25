from typing import Dict, List

def recursive_func(dct, param):
    """Рекурсивная функция поиска элемента по вложенным словарям"""
    if isinstance(dct, dict):
        if param in dct:
            return dct[param]
        for key, value in dct.items():
            if isinstance(value, (dict, list, tuple)):
                result = recursive_func(value, param)
                if result is not None:
                    return result

    elif isinstance(dct, (list, tuple)):
        for elem in dct:
            if isinstance(elem, (dict,list,tuple)):
                result = recursive_func(elem, param)
                if result is not None:
                    return result
    return None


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
        agerating = recursive_func(movie_data, 'ageRating') or None
        poster = movie_data.get('poster', {})
        poster_url = poster.get('url') if isinstance(poster, dict) else None
        return [name,description,kp_rate,imdb_rate,year,genres,agerating,poster_url]

    except Exception as e:
        print(f'Ошибка {e}')
        return []


