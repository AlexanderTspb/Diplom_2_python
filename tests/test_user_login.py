import allure
from data import UserLoginData

class TestStellarBurgersLoginUser: 

    @allure.description("Логин пользователя /api/auth/login")
    @allure.title("Логин пользователя c корректными email, password, name")
    def test_login_user_with_correct_parameters(self, init_user_client, create_user):
        data_dictionary = create_user.to_dict_correct(fields_to_remove = ['name'])
        response = init_user_client.login_user(data_dictionary)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] == True and body["accessToken"] is not None

    @allure.description("Логин пользователя /api/auth/login")
    @allure.title("Логин пользователя без поля email")
    def test_login_user_without_email_field(self, init_user_client, create_user):
        data_dictionary = create_user.to_dict_correct(fields_to_remove = ['name', 'email'])
        response = init_user_client.login_user(data_dictionary)
        body = response.json()

        assert response.status_code == 401
        assert body["success"] == False and body["message"] == UserLoginData.INCORRECT_PASSWORD_OR_EMAIL

    @allure.description("Логин пользователя /api/auth/login")
    @allure.title("Логин пользователя с пустым email")
    def test_login_user_with_empty_email(self, init_user_client, create_user):
        data_dictionary = create_user.to_dict_correct(fields_to_remove = ['name'], field_to_make_empty = ['email'])
        response = init_user_client.login_user(data_dictionary)
        body = response.json()

        assert response.status_code == 401
        assert body["success"] == False and body["message"] == UserLoginData.INCORRECT_PASSWORD_OR_EMAIL

    @allure.description("Логин пользователя /api/auth/login")
    @allure.title("Логин пользователя без поля пароля")
    def test_login_user_without_password_field(self, init_user_client, create_user):
        data_dictionary = create_user.to_dict_correct(fields_to_remove = ['name','password'])
        response = init_user_client.login_user(data_dictionary)
        body = response.json()

        assert response.status_code == 401
        assert body["success"] == False and body["message"] == UserLoginData.INCORRECT_PASSWORD_OR_EMAIL

    @allure.description("Логин пользователя /api/auth/login")
    @allure.title("Логин пользователя с пустым паролем")
    def test_login_user_with_empty_password(self, init_user_client, create_user):
        data_dictionary = create_user.to_dict_correct(fields_to_remove = ['name'], field_to_make_empty = ['password'])
        response = init_user_client.login_user(data_dictionary)
        body = response.json()

        assert response.status_code == 401
        assert body["success"] == False and body["message"] == UserLoginData.INCORRECT_PASSWORD_OR_EMAIL

    @allure.description("Логин пользователя /api/auth/login")
    @allure.title("Логин пользователя с некорректным email")
    def test_login_user_with_incorrect_email(self, init_user_client, create_user):
        email = create_user.get_email()
        updated_dictionary = {'email': f'{email}i'}
        data_dictionary = create_user.to_dict_correct(fields_to_remove = ['name'], updated_dictionary = updated_dictionary)
        response = init_user_client.login_user(data_dictionary)
        body = response.json()

        assert response.status_code == 401
        assert body["success"] == False and body["message"] == UserLoginData.INCORRECT_PASSWORD_OR_EMAIL
    
    @allure.description("Логин пользователя /api/auth/login")
    @allure.title("Логин пользователя с некорректным паролем")
    def test_login_user_with_incorrect_password(self, init_user_client, create_user):
        password = create_user.get_password()
        updated_dictionary = {'password': f'{password}i'}
        data_dictionary = create_user.to_dict_correct(fields_to_remove = ['name'], updated_dictionary = updated_dictionary)
        response = init_user_client.login_user(data_dictionary)
        body = response.json()
        
        assert response.status_code == 401
        assert body["success"] == False and body["message"] == UserLoginData.INCORRECT_PASSWORD_OR_EMAIL
        