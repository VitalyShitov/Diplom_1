import pytest

from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

INGREDIENT_DATA = [
    (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
    (INGREDIENT_TYPE_SAUCE, "sour cream", 200),
    (INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
    (INGREDIENT_TYPE_FILLING, "cutlet", 100),
    (INGREDIENT_TYPE_FILLING, "dinosaur", 200),
    (INGREDIENT_TYPE_FILLING, "sausage", 300),
    (INGREDIENT_TYPE_FILLING, "неизвестная начинка", 0),
]


class TestIngredient:

    @pytest.mark.parametrize("ingredient_type, name, price",
                             INGREDIENT_DATA,
                             ids=[f"{t}_{n}_{p}" for t, n, p in INGREDIENT_DATA])
    def test_get_name_returns_name(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_name() == name

    @pytest.mark.parametrize("ingredient_type, name, price",
                             INGREDIENT_DATA,
                             ids=[f"{t}_{n}_{p}" for t, n, p in INGREDIENT_DATA])
    def test_get_price_returns_price(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_price() == price

    @pytest.mark.parametrize("ingredient_type, name, price",
                             [
                                 (INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
                                 (INGREDIENT_TYPE_FILLING, "cutlet", 100),
                             ],
                             ids=["sauce", "filling"])
    def test_get_type_returns_type(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_type() == ingredient_type
