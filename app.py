import os
from order_service import calculate_order_total


def main() -> None:
    customer_name = os.getenv("CUSTOMER_NAME", "Guest")
    product_name = os.getenv("PRODUCT_NAME", "Laptop Bag")
    unit_price = float(os.getenv("UNIT_PRICE", "1200"))
    quantity = int(os.getenv("QUANTITY", "2"))
    discount_percent = float(os.getenv("DISCOUNT_PERCENT", "10"))
    environment = os.getenv("APP_ENV", "development")

    result = calculate_order_total(unit_price, quantity, discount_percent)

    print("=" * 45)
    print("Python Order Processing Application")
    print("=" * 45)
    print(f"Environment     : {environment}")
    print(f"Customer        : {customer_name}")
    print(f"Product         : {product_name}")
    print(f"Quantity        : {quantity}")
    print(f"Subtotal        : INR {result['subtotal']:.2f}")
    print(f"Discount        : INR {result['discount_amount']:.2f}")
    print(f"Final Amount    : INR {result['final_amount']:.2f}")
    print("Order processed successfully.")


if __name__ == "__main__":
    main()
