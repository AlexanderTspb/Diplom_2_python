import allure
from data import OrderGetOrdersData

class TestStellarBurgersGetOrders: 

    @allure.description("Получение заказа конкретного пользователя api/orders")
    @allure.title("Получение заказа c корректными данными с авторизацией")
    def test_get_orders_with_correct_parameters_with_authorization(self, init_order_client, create_orders_for_user):
        access_token = create_orders_for_user
        response = init_order_client.get_orders(access_token = access_token)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] == True and len(body["orders"]) > 0


    @allure.description("Получение заказа конкретного пользователя api/orders")
    @allure.title("Получение заказа c корректными данными без авторизации")
    def test_get_orders_with_correct_parameters_without_authorization(self, init_order_client, create_orders_for_user):
        create_orders = create_orders_for_user
        response = init_order_client.get_orders_without_authorization()
        body = response.json()
        
        assert response.status_code == 401
        assert body["success"] == False and body["message"] == OrderGetOrdersData.NOT_AUTHORIZATION
        