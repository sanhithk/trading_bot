def validate_symbol(symbol: str) -> bool:
    """
    Basic validation for trading symbol.
    Expects format like BTCUSDT.
    """
    if not symbol or len(symbol) < 3:
        return False
    return symbol.isalnum()

def validate_side(side: str) -> bool:
    """
    Validates order side.
    """
    return side.upper() in ['BUY', 'SELL']

def validate_order_type(order_type: str) -> bool:
    """
    Validates order type.
    """
    return order_type.upper() in ['MARKET', 'LIMIT']

def validate_quantity(quantity_str: str) -> bool:
    """
    Validates quantity is a positive number.
    """
    try:
        qty = float(quantity_str)
        return qty > 0
    except ValueError:
        return False

def validate_price(price_str: str) -> bool:
    """
    Validates price is a positive number.
    """
    try:
        price = float(price_str)
        return price > 0
    except ValueError:
        return False
