import allure
from data import UserUpdateData

class TestStellarBurgersUpdateUser: 

    @allure.description("Обновление пользователя /api/auth/user")
    @allure.title("Обновление email пользователя c авторизацией")
    def test_update_user_email_with_authorization(self, init_user_client, create_user, login_user):
        email = create_user.get_email()
        updated_email = f'{email}new'
        create_user.update_email(updated_email)
        data_dictionary = create_user.to_dict_correct(fields_to_remove = ['name', 'password'])
        access_token = login_user
        response = init_user_client.update_user(access_token = access_token, update_data = data_dictionary)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] == True and body["user"]["email"] == updated_email

    @allure.description("Обновление пользователя /api/auth/user")
    @allure.title("Обновление username пользователя c авторизацией")
    def test_update_user_username_with_authorization(self, init_user_client, create_user, login_user):
        username = create_user.get_name()
        updated_username = f'{username}new'
        updated_dictionary = {'name': updated_username}
        data_dictionary = create_user.to_dict_correct(fields_to_remove = ['email', 'password'], updated_dictionary = updated_dictionary)
        access_token = login_user
        response = init_user_client.update_user(access_token = access_token, update_data = data_dictionary)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] == True and body["user"]["name"] == updated_username

    @allure.description("Обновление пользователя /api/auth/user")
    @allure.title("Обновление password пользователя c авторизацией")
    def test_update_user_password_with_authorization(self, init_user_client, create_user, login_user):
        password = create_user.get_password()
        updated_password = f'{password}new'
        create_user.update_password(updated_password)
        data_dictionary = create_user.to_dict_correct(fields_to_remove = ['email', 'name'])
        access_token = login_user
        response = init_user_client.update_user(access_token = access_token, update_data = data_dictionary)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] == True

    @allure.description("Обновление пользователя /api/auth/user")
    @allure.title("Обновление email пользователя без авторизации")
    def test_update_user_email_without_authorization(self, init_user_client, create_user):
        email = create_user.get_email()
        updated_email = f'{email}new'
        updated_dictionary = {'email': updated_email}
        data_dictionary = create_user.to_dict_correct(fields_to_remove = ['name', 'password'], updated_dictionary = updated_dictionary)
        response = init_user_client.update_user_without_authorization(update_data = data_dictionary)
        body = response.json()

        assert response.status_code == 401
        assert body["success"] == False and body["message"] == UserUpdateData.NOT_AUTHORIZATION

    @allure.description("Обновление пользователя /api/auth/user")
    @allure.title("Обновление username пользователя без авторизации")
    def test_update_user_username_without_authorization(self, init_user_client, create_user):
        username = create_user.get_name()
        updated_username = f'{username}new'
        updated_dictionary = {'name': updated_username}
        data_dictionary = create_user.to_dict_correct(fields_to_remove = ['email', 'password'], updated_dictionary = updated_dictionary)
        response = init_user_client.update_user_without_authorization(update_data = data_dictionary)
        body = response.json()

        assert response.status_code == 401
        assert body["success"] == False and body["message"] == UserUpdateData.NOT_AUTHORIZATION

    @allure.description("Обновление пользователя /api/auth/user")
    @allure.title("Обновление password пользователя без авторизации")
    def test_update_user_password_without_authorization(self, init_user_client, create_user):
        password = create_user.get_password()
        updated_password = f'{password}new'
        updated_dictionary = {'password': updated_password}
        data_dictionary = create_user.to_dict_correct(fields_to_remove = ['email', 'name'], updated_dictionary = updated_dictionary)
        response = init_user_client.update_user_without_authorization(update_data = data_dictionary)
        body = response.json()

        assert response.status_code == 401
        assert body["success"] == False and body["message"] == UserUpdateData.NOT_AUTHORIZATION

    @allure.description("Обновление пользователя /api/auth/user")
    @allure.title("Обновление email пользователя c авторизацией на уже существующий в системе email")
    def test_update_user_email_with_authorization_when_updated_email_already_exists(self, init_user_client, create_user, create_second_user, login_user):
        updated_email = create_second_user.get_email()
        updated_dictionary = {'email': updated_email}
        data_dictionary = create_user.to_dict_correct(fields_to_remove = ['name', 'password'], updated_dictionary = updated_dictionary)
        access_token = login_user
        response = init_user_client.update_user(access_token = access_token, update_data = data_dictionary)
        body = response.json()

        assert response.status_code == 403
        assert body["success"] == False and body["message"] == UserUpdateData.USER_ALREADY_EXISTS
        