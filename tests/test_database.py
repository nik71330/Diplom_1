from src.bun import Bun
from src.database import Database
from src.ingredient import Ingredient
from src.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from tests import data


def test_available_buns_returns_list_of_buns():
    db = Database()

    buns = db.available_buns()

    assert isinstance(buns, list)
    assert all(isinstance(b, Bun) for b in buns)


def test_available_buns_returns_expected_count():
    db = Database()

    buns = db.available_buns()

    assert len(buns) == data.EXPECTED_BUNS_COUNT


def test_available_buns_items_expose_name_and_price():
    db = Database()

    buns = db.available_buns()

    for bun in buns:
        assert isinstance(bun.get_name(), str) and bun.get_name() != ""
        assert bun.get_price() > 0


def test_available_ingredients_returns_list_of_ingredients():
    db = Database()

    ingredients = db.available_ingredients()

    assert isinstance(ingredients, list)
    assert all(isinstance(i, Ingredient) for i in ingredients)


def test_available_ingredients_returns_expected_count():
    db = Database()

    ingredients = db.available_ingredients()

    assert len(ingredients) == data.EXPECTED_INGREDIENTS_COUNT


def test_available_ingredients_contain_sauce_and_filling_types():
    db = Database()

    ingredients = db.available_ingredients()
    types = {i.get_type() for i in ingredients}

    assert INGREDIENT_TYPE_SAUCE in types
    assert INGREDIENT_TYPE_FILLING in types


def test_available_ingredients_items_expose_name_and_price():
    db = Database()

    ingredients = db.available_ingredients()

    for ing in ingredients:
        assert isinstance(ing.get_name(), str) and ing.get_name() != ""
        assert ing.get_price() > 0
