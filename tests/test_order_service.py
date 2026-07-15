import pytest
from order_service import calculate_order_total


def test_total_with_discount() -> None:
    result = calculate_order_total(1000, 2, 10)
    assert result == {"subtotal": 2000, "discount_amount": 200, "final_amount": 1800}


def test_total_without_discount() -> None:
    assert calculate_order_total(500, 3)["final_amount"] == 1500


def test_invalid_quantity() -> None:
    with pytest.raises(ValueError, match="Quantity must be greater than zero"):
        calculate_order_total(500, 0)
