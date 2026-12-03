import pytest

from praktikum.database import Database
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

BUNS_DATA = [
    (0, "black bun", 100),
    (1, "white bun", 200),
    (2, "red bun", 300),
]

INGREDIENTS_DATA = [
    (0, INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
    (1, INGREDIENT_TYPE_SAUCE, "sour cream", 200),
    (2, INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
    (3, INGREDIENT_TYPE_FILLING, "cutlet", 100),
    (4, INGREDIENT_TYPE_FILLING, "dinosaur", 200),
    (5, INGREDIENT_TYPE_FILLING, "sausage", 300),
]


class TestDatabase:

    def test_available_buns_returns_list(self):
        database = Database()
        assert isinstance(database.available_buns(), list)

    def test_available_buns_count(self):
        database = Database()
        assert len(database.available_buns()) == 3

    def test_available_buns_all_are_buns(self):
        database = Database()
        assert all(isinstance(bun, Bun) for bun in database.available_buns())

    @pytest.mark.parametrize("index, name, price", BUNS_DATA,
                             ids=["black_bun", "white_bun", "red_bun"])
    def test_available_bun_name(self, index, name, price):
        database = Database()
        bun = database.available_buns()[index]
        assert bun.get_name() == name

    @pytest.mark.parametrize("index, name, price", BUNS_DATA,
                             ids=["black_bun", "white_bun", "red_bun"])
    def test_available_bun_price(self, index, name, price):
        database = Database()
        bun = database.available_buns()[index]
        assert bun.get_price() == price

    def test_available_ingredients_returns_list(self):
        database = Database()
        assert isinstance(database.available_ingredients(), list)

    def test_available_ingredients_count(self):
        database = Database()
        assert len(database.available_ingredients()) == 6

    def test_available_ingredients_all_are_ingredients(self):
        database = Database()
        assert all(isinstance(ingredient, Ingredient)
                   for ingredient in database.available_ingredients())

    @pytest.mark.parametrize("index, ingredient_type, name, price", INGREDIENTS_DATA,
                             ids=["hot_sauce", "sour_cream", "chili_sauce",
                                  "cutlet", "dinosaur", "sausage"])
    def test_available_ingredient_type(self, index, ingredient_type, name, price):
        database = Database()
        ingredient = database.available_ingredients()[index]
        assert ingredient.get_type() == ingredient_type

    @pytest.mark.parametrize("index, ingredient_type, name, price", INGREDIENTS_DATA,
                             ids=["hot_sauce", "sour_cream", "chili_sauce",
                                  "cutlet", "dinosaur", "sausage"])
    def test_available_ingredient_name(self, index, ingredient_type, name, price):
        database = Database()
        ingredient = database.available_ingredients()[index]
        assert ingredient.get_name() == name

    @pytest.mark.parametrize("index, ingredient_type, name, price", INGREDIENTS_DATA,
                             ids=["hot_sauce", "sour_cream", "chili_sauce",
                                  "cutlet", "dinosaur", "sausage"])
    def test_available_ingredient_price(self, index, ingredient_type, name, price):
        database = Database()
        ingredient = database.available_ingredients()[index]
        assert ingredient.get_price() == price

    def test_each_database_instance_has_own_data(self):
        first = Database()
        second = Database()
        first.available_buns().append(Bun("extra bun", 999))
        assert len(second.available_buns()) == 3
