import pytest

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


@pytest.fixture
def bun():
    return Bun("black bun", 100)


@pytest.fixture
def sauce():
    return Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)


@pytest.fixture
def filling():
    return Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 300)


@pytest.fixture
def burger():
    return Burger()
