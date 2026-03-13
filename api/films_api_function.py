import requests
import logging
from typing import List,Dict,Optional,Any
from datetime import datetime
import json
from config_data.config import API_KEY
import http.client


BASE_URL = 'https://api.poiskkino.dev/v1.4/movie?'


def get_search_on_filmsname(filmsname: str):
    conn = http.client.HTTPSConnection("api.poiskkino.dev")

    headers = {'X-API-KEY': f'{API_KEY}'}

    conn.request("GET", f"/v1.4/movie/search", headers=headers)

    res = conn.getresponse()
    data = res.read()

    print(data.decode("utf-8"))

get_search_on_filmsname('Гарри Поттер')
