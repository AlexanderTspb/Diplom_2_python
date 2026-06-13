import pytest
import random
from clients.user_client import UserClient
from data_classes.user import User
from clients.order_client import OrderClient
from data_classes.order import Order


@pytest.fixture(scope="session")
def init_user_client():
    return UserClient()


@pytest.fixture(scope="function")
def create_user(init_user_client, delete_user_list):
    user = User()
    data_dictionary_user = user.to_dict_correct()
    response = init_user_client.create_user(data_dictionary_user)
    yield user
    if response.status_code == 200:
        delete_user_list.append(user)


@pytest.fixture(scope="session")
def create_second_user(init_user_client, delete_user_list):
    user = User()
    data_dictionary_user = user.to_dict_correct()
    response = init_user_client.create_user(data_dictionary_user)
    yield user
    if response.status_code == 200:
        delete_user_list.append(user)


@pytest.fixture(scope="function")
def login_user(init_user_client, create_user):
    data_dictionary_user = create_user.to_dict_correct(
        fields_to_remove=['name'])
    response = init_user_client.login_user(data_dictionary_user)
    body = response.json()
    access_token = body["accessToken"]
    yield access_token


@pytest.fixture
def updated_dictionary(request, create_user):
    param = request.param
    if param == 'email':
        return {'email': f'{create_user.get_email()}i'}
    elif param == 'password':
        return {'password': f'{create_user.get_password()}i'}


@pytest.fixture(scope="session")
def init_order_client():
    return OrderClient()


@pytest.fixture(scope="function")
def create_order_obj():
    return Order()


@pytest.fixture(scope="function")
def create_orders_for_user(init_order_client, login_user):
    access_token = login_user
    quantity_of_orders = random.randint(1, 5)
    for i in range(quantity_of_orders):
        order = Order()
        data_dictionary_order = order.to_dict_correct()
        response = init_order_client.create(
            order=data_dictionary_order, access_token=access_token)

    return access_token


@pytest.fixture(scope="session")
def delete_user_list(init_user_client):
    users_to_delete = []
    yield users_to_delete
    if len(users_to_delete) > 0:
        for user in users_to_delete:
            data_dictionary_login = user.to_dict_correct(
                fields_to_remove=['name'])
            response_login = init_user_client.login_user(data_dictionary_login)
            if (response_login.status_code) == 200:
                body_response_login = response_login.json()
                access_token = body_response_login["accessToken"]
                response_delete = init_user_client.delete_user(access_token)
