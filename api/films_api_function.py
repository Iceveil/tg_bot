from http.client import responses

import requests
import logging
from typing import List,Dict,Optional,Any
from datetime import datetime
import json
from config_data.config import API_KEY


BASE_URL = 'https://api.poiskkino.dev'


def get_search_on_filmsname( filmname: str ):
    search_query = filmname
    url = f'{BASE_URL}/v1.4/movie?name={search_query}'
    headers = {'X-API-KEY': f'{API_KEY}'}
    params = {'query': search_query}

    try:
        response = requests.get(url, params=params, headers=headers)
        if response.status_code == 200:
            result = response.json()
            print(json.dumps(result, indent=4, ensure_ascii=False))
        else:
            print(f'Произошла ошибка {response.status_code}')
    except requests.exceptions.RequestException as e:
        print(f'Произошла ошибка {e}')



get_search_on_filmsname('Интерстеллар')
