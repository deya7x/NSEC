"""Day 2 example 2: lists, tuples, indexing, slicing and a shopping cart."""

# A list is ordered and mutable. A cart can gain or lose items.
cart = [
    {"item": "Notebook", "unit_price": 45.00, "quantity": 2},
    {"item": "Pen", "unit_price": 10.00, "quantity": 5},
]

# Add a new line item.
cart.append({"item": "Ruler", "unit_price": 20.00, "quantity": 1})

print("Cart items:")
for line in cart:
    line_total = line["unit_price"] * line["quantity"]
    print(f"- {line['item']}: {line['quantity']} × ₹{line['unit_price']:.2f} = ₹{line_total:.2f}")

subtotal = sum(line["unit_price"] * line["quantity"] for line in cart)
discount_rate = 0.10
discount = subtotal * discount_rate
print(f"Subtotal: ₹{subtotal:.2f}")
print(f"Discount: ₹{discount:.2f}")
print(f"Payable : ₹{subtotal - discount:.2f}")

# Tuple: fixed pair representing (latitude, longitude).
college_location = (22.5726, 88.3639)
latitude, longitude = college_location  # tuple unpacking
print(f"College coordinates: {latitude}, {longitude}")

# Slicing creates a new list containing the selected elements.
first_two_items = cart[:2]
print("First two line items:", [line["item"] for line in first_two_items])
