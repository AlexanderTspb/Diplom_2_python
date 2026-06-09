import allure
from data import OrderCreateData

class TestStellarBurgersCreateOrder: 

    @allure.description("Создание заказа api/orders")
    @allure.title("Создание заказа c корректными данными с авторизацией")
    def test_create_order_with_correct_parameters_with_authorization(self, init_order_client, create_order_obj, login_user):
        data_dictionary_order = create_order_obj.to_dict_correct()
        access_token = login_user
        response = init_order_client.create(order = data_dictionary_order, access_token = access_token)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] == True and len(body["order"]["ingredients"]) > 0

    @allure.description("Создание заказа api/orders")
    @allure.title("Создание заказа c с неверным хешем ингредиентов с авторизацией")
    def test_create_order_with_uncorrect_hash_ingredient_with_authorization(self, init_order_client, create_order_obj, login_user):
        ingredients_list = create_order_obj.get_ingredients()
        ingredients_list[0] = ingredients_list[0] + 'i'
        updated_dictionary = {'ingredients': ingredients_list}
        data_dictionary_order = create_order_obj.to_dict_correct(updated_dictionary = updated_dictionary)
        access_token = login_user
        response = init_order_client.create(order = data_dictionary_order, access_token = access_token)
        
        assert response.status_code == 500

    @allure.description("Создание заказа api/orders")
    @allure.title("Создание заказа без ингредиентов с авторизацией")
    def test_create_order_without_ingredients_with_authorization(self, init_order_client, create_order_obj, login_user):
        data_dictionary_order = create_order_obj.to_dict_correct(field_to_make_empty = ['ingredients'])
        access_token = login_user
        response = init_order_client.create(order = data_dictionary_order, access_token = access_token)
        body = response.json()

        assert response.status_code == 400
        assert body["success"] == False and body["message"] == OrderCreateData.NO_INGREDIENTS

    @allure.description("Создание заказа api/orders")
    @allure.title("Создание заказа c корректными данными без авторизации")
    def test_create_order_with_correct_parameters_without_authorization(self, init_order_client, create_order_obj):
        data_dictionary_order = create_order_obj.to_dict_correct()
        response = init_order_client.create_order_without_authorization(order = data_dictionary_order)
        body = response.json()
        
        assert response.status_code == 200
        assert body["success"] == True and body["order"]["number"] is not None

    @allure.description("Создание заказа api/orders")
    @allure.title("Создание заказа c некорректным хэшем ингредиента без авторизации")
    def test_create_order_with_uncorrect_hash_ingredient_without_authorization(self, init_order_client, create_order_obj):
        ingredients_list = create_order_obj.get_ingredients()
        ingredients_list[0] = ingredients_list[0] + 'i'
        updated_dictionary = {'ingredients': ingredients_list}
        data_dictionary_order = create_order_obj.to_dict_correct(updated_dictionary = updated_dictionary)
        response = init_order_client.create_order_without_authorization(order = data_dictionary_order)

        assert response.status_code == 500

    @allure.description("Создание заказа api/orders")
    @allure.title("Создание заказа без ингредиентов без авторизации")
    def test_create_order_without_ingredients_without_authorization(self, init_order_client, create_order_obj):
        data_dictionary_order = create_order_obj.to_dict_correct(field_to_make_empty = ['ingredients'])
        response = init_order_client.create_order_without_authorization(order = data_dictionary_order)
        body = response.json()

        assert response.status_code == 400
        assert body["success"] == False and body["message"] == OrderCreateData.NO_INGREDIENTS
        