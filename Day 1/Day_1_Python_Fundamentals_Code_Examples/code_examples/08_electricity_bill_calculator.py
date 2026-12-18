"""Mini-project: electricity bill using slab-based conditional logic.

Illustrative training rates only; these are not actual utility tariffs.
- First 100 units: Rs. 3 per unit
- Next 100 units: Rs. 5 per unit
- Above 200 units: Rs. 7 per unit
"""

customer_name = input("Customer name: ").strip() or "Customer"

try:
    units = float(input("Units consumed: "))
    if units < 0:
        raise ValueError("Units consumed cannot be negative.")
except ValueError as error:
    print("Please enter a valid non-negative number of units.")
    print("Details:", error)
else:
    if units <= 100:
        amount = units * 3
    elif units <= 200:
        amount = 100 * 3 + (units - 100) * 5
    else:
        amount = 100 * 3 + 100 * 5 + (units - 200) * 7

    print("\n--- ELECTRICITY BILL ---")
    print(f"Customer : {customer_name}")
    print(f"Units    : {units:.0f}")
    print(f"Amount   : Rs. {amount:.2f}")
    print("-----------------------")
