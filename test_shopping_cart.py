import pytest
from shopping_cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart()


def test_empty_cart(cart):
    assert cart.get_item_count() == 0


def test_add_item(cart):
    cart.add_item("Apple")
    cart.add_item("Banana")
    assert cart.get_item_count() == 2


def test_clear(cart):
    cart.add_item("Orange")
    assert cart.get_item_count() == 1
    cart.clear()
    assert cart.get_item_count() == 0