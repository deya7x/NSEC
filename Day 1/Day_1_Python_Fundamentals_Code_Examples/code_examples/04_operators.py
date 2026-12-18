"""Demonstrates arithmetic, comparison and logical operators."""

price = 250.0
quantity = 3
discount_percent = 10

subtotal = price * quantity
discount = subtotal * discount_percent / 100
final_total = subtotal - discount

print(f"Subtotal: Rs. {subtotal:.3f}")
print(f"Discount: Rs. {discount:.2f}")
print(f"Final amount: Rs. {final_total:.2f}")

# Comparison operators return True or False.
print("\nIs final amount above Rs. 500?", final_total > 500)
print("Is quantity between 1 and 5?", quantity >= 1 and quantity <= 5)
print("Is quantity not zero?", not (quantity == 0))

# Modulo (%) returns the remainder and can be used for parity checks.
number = 17
print(f"\n{number} % 2 = {number % 2}")
print("Is the number even?", number % 2 == 0)
