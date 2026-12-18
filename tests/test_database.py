from praktikum.database import Database
from data import mock_buns, mock_ingredients


class TestDatabase:
    def test_available_buns_returns_buns(self):
        # Создаём экземпляр Database
        db = Database()

        # Подменяем реальные списки на мокированные
        db.buns = mock_buns
        db.ingredients = mock_ingredients

        # Проверяем, что методы возвращают замокированные данные
        assert db.available_buns() == mock_buns

    def test_available_ingredients_returns_ingredients(self):
        # Создаём экземпляр Database
        db = Database()

        # Подменяем реальные списки на мокированные
        db.buns = mock_buns
        db.ingredients = mock_ingredients

        # Проверяем, что методы возвращают замокированные данные
        assert db.available_ingredients() == mock_ingredients
