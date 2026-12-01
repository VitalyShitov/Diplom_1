import pytest
from unittest.mock import Mock
from praktikum.burger import Burger


class TestBurgerGetPrice:

    def test_price_bun_and_ingredients(self):
        bun = Mock()
        bun.get_price.return_value = 100
        sauce = Mock()
        sauce.get_price.return_value = 50
        filling = Mock()
        filling.get_price.return_value = 200

        burger = Burger()
        burger.set_buns(bun)
        burger.add_ingredient(sauce)
        burger.add_ingredient(filling)

        assert burger.get_price() == 450

    def test_price_only_bun(self):
        bun = Mock()
        bun.get_price.return_value = 150

        burger = Burger()
        burger.set_buns(bun)

        assert burger.get_price() == 300

    def test_price_empty_burger_raises(self):
        burger = Burger()
        with pytest.raises(AttributeError):
            burger.get_price()


class TestBurgerIngredientsManagement:

    def test_remove_ingredient(self):
        burger = Burger()
        sauce = Mock()
        filling = Mock()
        burger.add_ingredient(sauce)
        burger.add_ingredient(filling)

        burger.remove_ingredient(0)

        assert burger.ingredients == [filling]

    def test_move_ingredient(self):
        burger = Burger()
        sauce = Mock()
        filling = Mock()
        burger.add_ingredient(sauce)
        burger.add_ingredient(filling)

        burger.move_ingredient(1, 0)  # заполняющий слой уходит наверх

        assert burger.ingredients == [filling, sauce]


class TestBurgerGetReceipt:

    def test_receipt_structure(self):
        bun = Mock()
        bun.get_name.return_value = 'Краторная булка'
        bun.get_price.return_value = 100
        sauce = Mock()
        sauce.get_type.return_value = 'SAUCE'
        sauce.get_name.return_value = 'Соус традиционный'
        sauce.get_price.return_value = 50

        burger = Burger()
        burger.set_buns(bun)
        burger.add_ingredient(sauce)

        receipt = burger.get_receipt()
        lines = receipt.split('\n')

        assert lines[0] == '(==== Краторная булка ====)'
        assert lines[1] == '= sauce Соус традиционный ='
        assert lines[2] == '(==== Краторная булка ====)'
        assert lines[-1] == 'Price: 250'  # 100*2 + 50

    def test_receipt_multiple_ingredients_order(self):
        bun = Mock()
        bun.get_name.return_value = 'Булка'
        bun.get_price.return_value = 200
        filling = Mock()
        filling.get_type.return_value = 'FILLING'
        filling.get_name.return_value = 'Котлета'
        filling.get_price.return_value = 300
        sauce = Mock()
        sauce.get_type.return_value = 'SAUCE'
        sauce.get_name.return_value = 'Соус'
        sauce.get_price.return_value = 100

        burger = Burger()
        burger.set_buns(bun)
        burger.add_ingredient(filling)
        burger.add_ingredient(sauce)

        lines = burger.get_receipt().split('\n')
        assert lines == [
            '(==== Булка ====)',
            '= filling Котлета =',
            '= sauce Соус =',
            '(==== Булка ====)',
            '',
            'Price: 800',  # 200*2 + 300 + 100
        ]
