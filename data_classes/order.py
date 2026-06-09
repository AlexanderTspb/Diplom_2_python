from faker import Faker
from helpers import BurgerData

fake = Faker('ru_RU')

class Order:

    burger_data = BurgerData()

    def __init__(self, ingredients=None):

        self.ingredients = ingredients if ingredients is not None else self.get_random_ingredients()
        self.order_dictionary = {  
            "ingredients": self.ingredients
        }

    def get_ingredients(self):
        return self.ingredients    
        
    def get_random_ingredients(self):
        ingredients = self.burger_data.create_burgers_list(1)
        return ingredients

    def to_dict_correct(self, fields_to_remove=None, field_to_make_empty = None, updated_dictionary = None):
        
        temp_dict = self.order_dictionary.copy()
        if updated_dictionary is not None:
            self.update_dictionary(temp_dict, updated_dictionary)
        if field_to_make_empty:
            self.make_empty_dictionary_fields(temp_dict, field_to_make_empty)
        if fields_to_remove:
            self.remove_dictionary_fields(temp_dict, fields_to_remove)
        return temp_dict
    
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
                if isinstance(original_dictionary[field], list):
                    original_dictionary[field] = []
                else:
                    original_dictionary[field] = ""
        return original_dictionary
    