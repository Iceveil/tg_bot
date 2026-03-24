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
        name = movie_data['name']
        description = movie_data['description']
        kp_rate = movie_data['rating']['kp']
        imdb_rate = movie_data['rating']['imdb']
        year = movie_data['year']
        genres = ", ".join([genre['name'] for genre in movie_data['genres']])
        agerating = recursive_func(movie_data, 'ageRating')
        poster_url = movie_data['poster']['url']

        return [name,description,kp_rate,imdb_rate,year,genres,agerating,poster_url]

    except Exception as e:
        print(f'Ошибка {e}')
        return []


