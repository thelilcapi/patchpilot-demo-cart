def calculate_total(items: list[dict], discount_pct: float = 0.0) -> float:
    subtotal = sum(item["price"] * item["qty"] for item in items)
    # Bug 1: forgot / 100.0 on discount_pct
    # Bug 2: negative qty or discount_pct > 100 not validated
    return round(subtotal - (subtotal * discount_pct), 2)
