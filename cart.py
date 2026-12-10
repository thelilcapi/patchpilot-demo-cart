def calculate_total(items: list[dict], discount_pct: float = 0.0) -> float:
    subtotal = sum(item["price"] * item["qty"] for item in items)
    return round(subtotal * (1 - discount_pct / 100.0), 2)
