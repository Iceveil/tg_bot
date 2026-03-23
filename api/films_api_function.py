import requests
import logging
from typing import List,Dict,Optional,Any
from datetime import datetime
import json
from config_data.config import API_KEY, BASE_URL
import pprint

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



def get_search_on_filmsname( filmname: str ):
    """Функция поиска фильмов и сериалов по названию"""
    search_query = filmname
    url = f'{BASE_URL}/v1.4/movie/search?query={search_query}'
    headers = {'X-API-KEY': f'{API_KEY}'}

    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            result = response.json()
            pprint.pprint(result)
            film_name = result['docs'][0]["name"]
            description = result['docs'][0]['description']
            rate_kp = result['docs'][0]['rating']['kp']
            rate_imdb = result['docs'][0]['rating']['imdb']
            year_produce = result['docs'][0]['year']
            genre_lst = []
            for name in  result['docs'][0]['genres']:
                genre = name['name']
                genre_lst.append(genre)
            agerating = recursive_func(dct = result, param = 'ageRating')
            poster_url = result['docs'][0]['poster']['url']
            return_list = [film_name, description, rate_kp, rate_imdb, year_produce, genre_lst, agerating, poster_url]
            return return_list

        else:
            print(f'Произошла ошибка {response.status_code}')
    except requests.exceptions.RequestException as e:
        print(f'Произошла ошибка {e}')


def search_movie_by_rating(first_number: str, second_number: str):
    """Функция, выполняющая запрос по фильмам и сериалам на основании введённого рейтинга пользователем"""
    search_query = f'{first_number}-{second_number}'
    url = f'{BASE_URL}/v1.4/movie?rating.kp={search_query}&limit=250'
    headers = {'X-API-KEY': f'{API_KEY}'}
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            pprint.pprint(data)
            return data

        else:
            print(f'Произошла ошибка {response.status_code}')
    except requests.exceptions.RequestException as e:
        print(f'Произошла ошибка {e}')

search_movie_by_rating('8', '10')


def search_movie_by_low_budget():
    """Функция, выполняющая запрос по фильмам и сериалам ,бюджет которых меньше 100_000 долларов"""
    search_query = f'budget.value=1000-100000'
    url = f'{BASE_URL}/v1.4/movie?{search_query}&limit=250'
    headers = {'X-API-KEY': f'{API_KEY}'}
    try:
        response = requests.get(url,headers=headers)
        if response.status_code == 200:
            data = response.json()
            pprint.pprint(data)
            return data
        else:
            print(f'Произошла ошибка {response.status_code}')
    except requests.exceptions.RequestException as e:
        print(f'Произошла ошибка {e}')


def search_movie_by_high_budget():
    """Функция, выполняющая запрос по фильмам и сериалам ,бюджет которых больше 100_000_000 долларов"""
    search_query = f'budget.value=100000000-1000000000'
    url = f'{BASE_URL}/v1.4/movie?{search_query}&limit=250'
    headers = {'X-API-KEY': f'{API_KEY}'}
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            data = response.json()
            pprint.pprint(data)
            return data
        else:
            print(f'Произошла ошибка {response.status_code}')
    except requests.exceptions.RequestException as e:
        print(f'Произошла ошибка {e}')

