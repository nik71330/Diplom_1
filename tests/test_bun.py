import pytest

from src.bun import Bun
from tests import data


# При тестировании get_name варьируем только имя, цена фиксирована.
@pytest.mark.parametrize("name", ["White", " Sesame ", "Ржаная"])
def test_bun_get_name_returns_name(name):
    bun = Bun(name=name, price=data.BUN_PRICE)
    assert bun.get_name() == name


# При тестировании get_price варьируем только цену, имя фиксировано.
@pytest.mark.parametrize("price", [0, 2.99, 10.0])
def test_bun_get_price_returns_price(price):
    bun = Bun(name=data.BUN_NAME, price=price)
    assert bun.get_price() == price
