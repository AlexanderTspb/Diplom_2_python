import allure
from data_classes.user import User
from data import UserCreateData

class TestStellarBurgersCreateUser: 

    @allure.description("Создание пользователя /api/auth/register")
    @allure.title("Создание пользователя c корректными email, password, name")
    def test_create_user_with_correct_parameters(self, init_user_client, delete_user_list):
        user = User()
        data_dictionary = user.to_dict_correct()
        response = init_user_client.create_user(data_dictionary)
        body = response.json()
        delete_user_list.append(user)

        assert response.status_code == 200
        assert body["success"] == True and body["user"]["email"] is not None

    @allure.description("Создание пользователя /api/auth/register")
    @allure.title("Создание пользователя с пустым name")
    def test_create_user_with_empty_firstname(self, init_user_client):
        user = User()
        data_dictionary = user.to_dict_correct(field_to_make_empty = ['name'])
        response = init_user_client.create_user(data_dictionary)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] == False and body["message"] == UserCreateData.NOT_ENOUGH_DATA

    @allure.description("Создание пользователя /api/auth/register")
    @allure.title("Создание пользователя с пустым email")
    def test_create_user_with_empty_email(self, init_user_client):
        user = User()
        data_dictionary = user.to_dict_correct(field_to_make_empty = ['email'])
        response = init_user_client.create_user(data_dictionary)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] == False and body["message"] == UserCreateData.NOT_ENOUGH_DATA

    @allure.description("Создание пользователя /api/auth/register")
    @allure.title("Создание пользователя с пустым password")
    def test_create_user_with_empty_password(self, init_user_client):
        user = User()
        data_dictionary = user.to_dict_correct(field_to_make_empty = ['password'])
        response = init_user_client.create_user(data_dictionary)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] == False and body["message"] == UserCreateData.NOT_ENOUGH_DATA

    @allure.description("Создание пользователя /api/auth/register")
    @allure.title("Создание пользователя c данными, по которым уже создан пользователь")
    def test_create_user_when_user_already_exists(self, init_user_client, delete_user_list):
        user = User()
        data_dictionary = user.to_dict_correct()
        response = init_user_client.create_user(data_dictionary)
        response = init_user_client.create_user(data_dictionary)
        body = response.json()
        delete_user_list.append(user)

        assert response.status_code == 403
        assert body["success"] == False and body["message"] == UserCreateData.USER_ALREADY_EXISTS

    @allure.description("Создание пользователя /api/auth/register")
    @allure.title("Создание пользователя c email, с которым уже создан пользователь")
    def test_create_user_when_user_with_email_already_exists(self, init_user_client, delete_user_list):
        user = User()
        data_dictionary = user.to_dict_correct()
        response = init_user_client.create_user(data_dictionary)
        delete_user_list.append(user)
        email = user.get_email()
        new_user_with_existing_email = User(email)
        data_dictionary_new_user = new_user_with_existing_email.to_dict_correct()
        response = init_user_client.create_user(data_dictionary_new_user)
        body = response.json()
        
        assert response.status_code == 403
        assert body["success"] == False and body["message"] == UserCreateData.USER_ALREADY_EXISTS

    @allure.description("Создание пользователя /api/auth/register")
    @allure.title("Создание пользователя без поля name")
    def test_create_user_without_field_name(self, init_user_client):
        user = User()
        data_dictionary = user.to_dict_correct(fields_to_remove = ['name'])
        response = init_user_client.create_user(data_dictionary)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] == False and body["message"] == UserCreateData.NOT_ENOUGH_DATA
   
    @allure.description("Создание пользователя /api/auth/register")
    @allure.title("Создание пользователя без поля email")
    def test_create_user_without_field_email(self, init_user_client):
        user = User()
        data_dictionary = user.to_dict_correct(fields_to_remove = ['email'])
        response = init_user_client.create_user(data_dictionary)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] == False and body["message"] == UserCreateData.NOT_ENOUGH_DATA
   
    @allure.description("Создание пользователя /api/auth/register")
    @allure.title("Создание пользователя без поля password")
    def test_create_user_without_field_password(self, init_user_client):
        user = User()
        data_dictionary = user.to_dict_correct(fields_to_remove = ['password'])
        response = init_user_client.create_user(data_dictionary)
        body = response.json()
        
        assert response.status_code == 403
        assert body["success"] == False and body["message"] == UserCreateData.NOT_ENOUGH_DATA
        