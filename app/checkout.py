from app.fees import FEE, LIMIT


def charge(amount):
    """Refuse an order above LIMIT, then add the fee."""
    if amount > LIMIT:
        raise ValueError("order above limit")
    return amount + FEE
