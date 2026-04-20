from utils import greet

def test_greet_with_none_returns_default_message():
    result = greet(name=None)
    assert result == 'Hello, guest!'
