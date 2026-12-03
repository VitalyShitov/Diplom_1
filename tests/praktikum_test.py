from unittest.mock import Mock, patch, call

from praktikum.praktikum import main


@patch('builtins.print')
@patch('praktikum.praktikum.Burger')
@patch('praktikum.praktikum.Database')
class TestPraktikumMain:

    def test_main_creates_database(self, mock_database, mock_burger, mock_print):
        main()
        assert mock_database.called

    def test_main_creates_burger(self, mock_database, mock_burger, mock_print):
        main()
        assert mock_burger.called

    def test_main_sets_bun_from_available_buns(self, mock_database, mock_burger, mock_print):
        buns = [Mock(), Mock(), Mock()]
        mock_database.return_value.available_buns.return_value = buns

        main()

        mock_burger.return_value.set_buns.assert_called_once_with(buns[0])

    def test_main_adds_ingredients_in_order(self, mock_database, mock_burger, mock_print):
        ingredients = [Mock() for _ in range(6)]
        mock_database.return_value.available_ingredients.return_value = ingredients

        main()

        expected = [
            call(ingredients[1]),
            call(ingredients[4]),
            call(ingredients[3]),
            call(ingredients[5]),
        ]
        assert mock_burger.return_value.add_ingredient.mock_calls == expected

    def test_main_moves_ingredient(self, mock_database, mock_burger, mock_print):
        main()
        mock_burger.return_value.move_ingredient.assert_called_once_with(2, 1)

    def test_main_removes_ingredient(self, mock_database, mock_burger, mock_print):
        main()
        mock_burger.return_value.remove_ingredient.assert_called_once_with(3)

    def test_main_prints_receipt(self, mock_database, mock_burger, mock_print):
        receipt = Mock()
        mock_burger.return_value.get_receipt.return_value = receipt

        main()

        mock_print.assert_called_once_with(receipt)
