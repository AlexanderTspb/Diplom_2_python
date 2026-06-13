from clients.base_client import BaseClient
import allure
from url import Urls


class OrderClient(BaseClient):

    ORDER_PATH = Urls.ORDER_PATH

    @allure.step('Отправляем запрос на создание заказа с авторизацией {order}')
    def create(self, order, access_token):
        headers = {'Authorization': access_token}
        response = self.request(
            "POST",
            self.ORDER_PATH,
            headers=headers,
            json=order
        )
        return response

    @allure.step('Отправляем запрос на создание заказа без авторизации {order}')
    def create_order_without_authorization(self, order):
        response = self.request(
            "POST",
            self.ORDER_PATH,
            json=order
        )
        return response

    @allure.step('Отправляем запрос на получение заказов конкретного пользователя с авторизацией')
    def get_orders(self, access_token):
        headers = {'Authorization': access_token}
        response = self.request(
            "GET",
            self.ORDER_PATH,
            headers=headers,
        )
        return response

    @allure.step('Отправляем запрос на получение заказов конкретного пользователя без авторизации')
    def get_orders_without_authorization(self):
        response = self.request(
            "GET",
            self.ORDER_PATH
        )
        return response
