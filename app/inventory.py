def add_stock(stock, item, qty):
    """Add quantity to an item's stock and return the updated stock."""
    if qty < 0:
        raise ValueError("Quantity must not be negative")
    stock[item] = stock.get(item, 0) + qty
    return stock


def remove_stock(stock, item, qty):
    """Remove quantity from an item, or raise if insufficient stock exists."""
    if qty < 0:
        raise ValueError("Quantity must not be negative")
    if item not in stock or qty > stock[item]:
        raise ValueError("Insufficient stock")
    stock[item] -= qty
    return stock


def low_stock(stock, threshold):
    """Return items whose stock is at or below threshold."""
    # Preserve insertion order while filtering the stock dictionary.
    return {item: qty for item, qty in stock.items() if qty <= threshold}
