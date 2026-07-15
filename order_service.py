def calculate_order_total(unit_price: float, quantity: int, discount_percent: float = 0) -> dict[str, float]:
    if unit_price < 0:
        raise ValueError("Unit price cannot be negative.")
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")
    if not 0 <= discount_percent <= 100:
        raise ValueError("Discount percent must be between 0 and 100.")

    subtotal = unit_price * quantity
    discount_amount = subtotal * discount_percent / 100
    final_amount = subtotal - discount_amount
    return {
        "subtotal": round(subtotal, 2),
        "discount_amount": round(discount_amount, 2),
        "final_amount": round(final_amount, 2),
    }
