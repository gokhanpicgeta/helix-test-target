def greet(name):
    """Return a greeting string for the given name."""
    if name is None:
        return 'Hello, guest!'
    return f"Hello, {name}!"


def calculate_discount(price, discount_pct):
    """Return price after applying discount_pct percent off."""
    return price - (price * discount_pct / 100)
