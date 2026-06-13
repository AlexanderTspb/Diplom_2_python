import random

class IngredientsData:
    data = [
        {
            "_id": "61c0c5a71d1f82001bdaaa6d",
            "name": "Флюоресцентная булка R2-D3",
            "type": "bun"
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa6f",
            "name": "Мясо бессмертных моллюсков Protostomia",
            "type": "main"
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa70",
            "name": "Говяжий метеорит (отбивная)",
            "type": "main"
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa71",
            "name": "Биокотлета из марсианской Магнолии",
            "type": "main"
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa72",
            "name": "Соус Spicy-X",
            "type": "sauce"
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa6e",
            "name": "Филе Люминесцентного тетраодонтимформа",
            "type": "main"
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa73",
            "name": "Соус фирменный Space Sauce",
            "type": "sauce"
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa74",
            "name": "Соус традиционный галактический",
            "type": "sauce"
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa6c",
            "name": "Краторная булка N-200i",
            "type": "bun"
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa75",
            "name": "Соус с шипами Антарианского плоскоходца",
            "type": "sauce"
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa76",
            "name": "Хрустящие минеральные кольца",
            "type": "main"
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa77",
            "name": "Плоды Фалленианского дерева",
            "type": "main"
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa78",
            "name": "Кристаллы марсианских альфа-сахаридов",
            "type": "main"
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa79",
            "name": "Мини-салат Экзо-Плантаго",
            "type": "main"
        },
        {
            "_id": "61c0c5a71d1f82001bdaaa7a",
            "name": "Сыр с астероидной плесенью",
            "type": "main"
        }
    ]

    def sort_ingredients_buns(self):
        list_buns = []
        for ingredient in self.data:
            if ingredient.get("type") == "bun":
                list_buns.append(ingredient.get("_id"))
        return list_buns
    
    def sort_ingredients_ingredients(self):
        list_ingredients = []
        for ingredient in self.data:
            if ingredient.get("type") != "bun":
                list_ingredients.append(ingredient.get("_id"))
        return list_ingredients
    
class BurgerData(IngredientsData):

    def create_burgers_list(self, quantity_burgers: int) -> list:
        burger = []
        for i in range(quantity_burgers):
            burger_bun = self.choice_bun()
            list_of_burger_ingredients = self.choice_ingredients()
            burger.append(burger_bun)
            for ingredient in list_of_burger_ingredients:
                burger.append(ingredient)
        return burger
    
    def choice_bun(self):
        buns_list = self.sort_ingredients_buns()
        burger_bun = random.choice(buns_list)
        return burger_bun

    def choice_ingredients(self):
        ingredients_list = self.sort_ingredients_ingredients()
        quantity_of_ingredients = random.randint(1, len(ingredients_list))
        list_of_burger_ingredients = random.sample(
            ingredients_list,
            k=min(quantity_of_ingredients, len(ingredients_list))
        )
        return list_of_burger_ingredients  
    