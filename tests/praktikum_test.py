from unittest.mock import Mock, patch, call

from praktikum.praktikum import main


class TestPraktikumMain:

    @patch('builtins.print')
    @patch('praktikum.praktikum.Ingredient')
    @patch('praktikum.praktikum.Bun')
    @patch('praktikum.praktikum.Burger')
    @patch('praktikum.praktikum.Database')
    def test_main_assembles_burger_and_prints_receipt(
            self, mock_database, mock_burger, mock_bun, mock_ingredient, mock_print):
        buns = [Mock(), Mock(), Mock()]
        ingredients = [Mock() for _ in range(6)]

        mock_database.return_value.available_buns.return_value = buns
        mock_database.return_value.available_ingredients.return_value = ingredients

        main()

        mock_database.assert_called_once()
        mock_burger.assert_called_once()

        mock_burger.return_value.set_buns.assert_called_once_with(buns[0])
        mock_burger.return_value.add_ingredient.assert_has_calls([
            call(ingredients[1]),
            call(ingredients[4]),
            call(ingredients[3]),
            call(ingredients[5]),
        ])
        assert mock_burger.return_value.add_ingredient.call_count == 4

        mock_burger.return_value.move_ingredient.assert_called_once_with(2, 1)
        mock_burger.return_value.remove_ingredient.assert_called_once_with(3)

        mock_print.assert_called_once()
        mock_burger.return_value.get_receipt.assert_called_once()
