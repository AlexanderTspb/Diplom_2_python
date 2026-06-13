import requests
import allure
from url import Urls


class BaseClient:
    BASE_URL = Urls.BASE_URL

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def request(self, method, path, **kwargs):
        url = self.BASE_URL + path
        with allure.step(f'Отправляем запрос {method} {url}'):
            response = self.session.request(method, url, **kwargs)
            return response
