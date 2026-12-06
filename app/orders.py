def parse_orders(lines):
    """Turn comma-separated order lines into typed dictionaries."""
    orders = []
    for line in lines:
        order_id, item, qty, price = line.strip().split(",")
        orders.append({
            "id": int(order_id),
            "item": item,
            "qty": int(qty),
            "price": float(price),
        })
    return orders


def order_total(order):
    """Return quantity times price rounded to two decimals."""
    return round(order["qty"] * order["price"], 2)
