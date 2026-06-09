from clients.base_client import BaseClient
import allure

class UserClient(BaseClient):

    USER_PATH = "api/auth"

    @allure.step('Отправляем запрос на создание пользователя {user}')
    def create_user(self, user):
        response = self.request(
            "POST",
            f"{self.USER_PATH}/register",
            json=user
        )
        return response
    
    @allure.step('Отправляем запрос на логин пользователя {login}')
    def login_user(self, login):
        response = self.request(
            "POST",
            f"{self.USER_PATH}/login",
            json=login
        )
        return response
    
    @allure.step('Отправляем запрос на изменение данных пользователя {update_data}')
    def update_user(self, access_token, update_data):
        headers = {'Authorization': access_token}
        response = self.request(
            "PATCH",
            f"{self.USER_PATH}/user",
            headers = headers,
            json=update_data
        )
        return response
    
    @allure.step('Отправляем запрос на изменение данных пользователя без авторизации {update_data}')
    def update_user_without_authorization(self, update_data):
        response = self.request(
            "PATCH",
            f"{self.USER_PATH}/user",
            json=update_data
        )
        return response
    
    @allure.step('Отправляем запрос на удаление пользователя через access_token')
    def delete_user(self, access_token):
        headers = {'Authorization': access_token}
        response = self.request(
            "DELETE",
            f"{self.USER_PATH}/user",
            headers = headers,
        )
        return response
    