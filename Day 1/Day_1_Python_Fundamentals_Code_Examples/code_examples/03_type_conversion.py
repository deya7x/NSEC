"""Demonstrates explicit conversion from input strings to numbers."""

try:
    price_text = input("Enter item price: ").strip()
    quantity_text = input("Enter quantity: ").strip()

    price = float(price_text)
    quantity = int(quantity_text)

    if price < 0 or quantity < 0:
        raise ValueError("Price and quantity cannot be negative.")

    total = price * quantity
    print(f"Total amount: Rs. {total:.2f}")

except ValueError as error:
    print("Please enter a valid price and whole-number quantity.")
    print("Details:", error)
