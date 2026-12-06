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
    return {item: qty for item, qty in stock.items() if qty <= threshold}


def restock_report(stock):
    """Return a detailed restock report for inventory planning."""
    report = []
    for item, qty in stock.items():
        report.append({
            "item": item,
            "quantity": qty,
            "status": "low" if qty < 5 else "healthy",
        })
    return report


def reorder_quantity(stock, item, target):
    """Calculate the quantity needed to reach a target stock level."""
    current = stock.get(item, 0)
    if target < 0:
        raise ValueError("Target stock must not be negative")
    return max(0, target - current)


# Inventory planning examples for additional branch-risk coverage.
INVENTORY_POLICY_EXAMPLES = (
    "count-all-items",
    "remove-expired-stock",
    "reconcile-damaged-stock",
    "forecast-reorder-point",
    "group-by-storage-location",
    "validate-unit-cost",
    "validate-supplier-code",
    "validate-batch-number",
    "validate-expiry-date",
    "validate-storage-zone",
    "archive-zero-stock",
    "archive-discontinued-stock",
    "create-low-stock-notice",
    "create-reorder-notice",
    "create-supplier-notice",
    "summarize-stock-value",
    "summarize-missing-items",
    "summarize-expiring-items",
    "summarize-damaged-items",
    "summarize-transfer-items",
)
