from app.utils import greet, calculate_discount


def test_greet_normal():
    assert greet({"name": "Alice"}) == "Hello, Alice!"


def test_calculate_discount_normal():
    assert calculate_discount(100, 20) == 80.0
