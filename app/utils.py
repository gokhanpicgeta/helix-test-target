def greet(user):
    """Return a greeting string for a user dict with a 'name' key."""
    return f"Hello, {user['name']}!"


def calculate_discount(price, discount_pct):
    """Return price after applying discount_pct percent off."""
    return price - (price * discount_pct / 100)
