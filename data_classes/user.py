from faker import Faker
import random
import string
fake = Faker('ru_RU')


class User:

    def __init__(self, email=None, password=None, username=None):
        self.email = email if email is not None else self.create_email()
        self.password = password if password is not None else self.create_password()
        self.username = username if username is not None else self.create_user_name()
        self.user_dictionary = {
            "email": self.email,
            "password": self.password,
            "name": self.username
        }

    def get_email(self):
        return self.email

    def get_password(self):
        return self.password

    def get_name(self):
        return self.username

    @staticmethod
    def create_email():
        random_letter = random.choice(string.ascii_lowercase)
        random_number = random.randint(1, 999)
        email = fake.email()
        # Разделяем email на имя и домен по символу @
        username, domain = email.split('@')
        # Вставляем случайную букву и число перед @
        new_username = f"{username}-{random_letter}{random_number}"
        # Собираем email обратно
        email = f"{new_username}@{domain}"
        return email

    @staticmethod
    def create_user_name():
        random_letter = random.choice(string.ascii_lowercase)
        user_name = f'{fake.user_name()}_{random_letter}{random.randint(1, 999)}'
        return user_name

    @staticmethod
    def create_password():
        return fake.password(length=10)

    def to_dict_correct(self, fields_to_remove=None, field_to_make_empty=None, updated_dictionary=None):
        temp_dict = self.user_dictionary.copy()
        if updated_dictionary is not None:
            self.update_dictionary(temp_dict, updated_dictionary)
        if field_to_make_empty:
            self.make_empty_dictionary_fields(temp_dict, field_to_make_empty)
        if fields_to_remove:
            self.remove_dictionary_fields(temp_dict, fields_to_remove)
        return temp_dict

    def update_email(self, email):
        self.email = email
        self.user_dictionary["email"] = email

    def update_password(self, password):
        self.password = password
        self.user_dictionary["password"] = password

    def update_name(self, name):
        self.username = name
        self.user_dictionary["name"] = name

    def update_dictionary(self, original_dictionary, update_dictionary):
        for key, value in update_dictionary.items():
            if key in original_dictionary:
                original_dictionary[key] = value
        return original_dictionary

    def remove_dictionary_fields(self, original_dictionary, fields_to_remove):
        for field in fields_to_remove:
            original_dictionary.pop(field, None)
        return original_dictionary

    def make_empty_dictionary_fields(self, original_dictionary, field_to_make_empty):
        for field in field_to_make_empty:
            if field in original_dictionary:
                original_dictionary[field] = ""
        return original_dictionary
