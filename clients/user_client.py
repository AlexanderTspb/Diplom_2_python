from clients.base_client import BaseClient
import allure
from url import Urls


class UserClient(BaseClient):

    @allure.step('Отправляем запрос на создание пользователя {user}')
    def create_user(self, user):
        response = self.request(
            "POST",
            Urls.REGISTER_PATH,
            json=user
        )
        return response

    @allure.step('Отправляем запрос на логин пользователя {login}')
    def login_user(self, login):
        response = self.request(
            "POST",
            Urls.LOGIN_PATH,
            json=login
        )
        return response

    @allure.step('Отправляем запрос на изменение данных пользователя {update_data}')
    def update_user(self, access_token, update_data):
        headers = {'Authorization': access_token}
        response = self.request(
            "PATCH",
            Urls.USER_PATH,
            headers=headers,
            json=update_data
        )
        return response

    @allure.step('Отправляем запрос на изменение данных пользователя без авторизации {update_data}')
    def update_user_without_authorization(self, update_data):
        response = self.request(
            "PATCH",
            Urls.USER_PATH,
            json=update_data
        )
        return response

    @allure.step('Отправляем запрос на удаление пользователя через access_token')
    def delete_user(self, access_token):
        headers = {'Authorization': access_token}
        response = self.request(
            "DELETE",
            Urls.USER_PATH,
            headers=headers,
        )
        return response
