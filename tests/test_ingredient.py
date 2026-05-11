import pytest

from src.ingredient import Ingredient
from src.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING
from tests import data


# При тестировании get_type варьируем только тип, имя и цена фиксированы.
@pytest.mark.parametrize("ingredient_type", [INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING])
def test_ingredient_get_type_returns_type(ingredient_type):
    ing = Ingredient(ingredient_type=ingredient_type, name=data.SAUCE_NAME, price=data.SAUCE_PRICE)
    assert ing.get_type() == ingredient_type


# При тестировании get_name варьируем только имя, тип и цена фиксированы.
@pytest.mark.parametrize("name", ["BBQ", "Beef", "Сырный соус"])
def test_ingredient_get_name_returns_name(name):
    ing = Ingredient(ingredient_type=INGREDIENT_TYPE_SAUCE, name=name, price=data.SAUCE_PRICE)
    assert ing.get_name() == name


# При тестировании get_price варьируем только цену, тип и имя фиксированы.
@pytest.mark.parametrize("price", [0, 0.8, 3.2])
def test_ingredient_get_price_returns_price(price):
    ing = Ingredient(ingredient_type=INGREDIENT_TYPE_SAUCE, name=data.SAUCE_NAME, price=price)
    assert ing.get_price() == price
