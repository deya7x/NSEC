"""Day 2 example 4: dictionaries as a hash-map inventory lookup."""

inventory = {
    "PEN-001": {"name": "Blue Pen", "price": 10.00, "stock": 120},
    "BOOK-010": {"name": "Notebook", "price": 45.00, "stock": 45},
    "RULER-005": {"name": "30 cm Ruler", "price": 20.00, "stock": 18},
}


def show_product(product_code: str) -> None:
    """Look up and display one product without raising KeyError."""
    product = inventory.get(product_code)
    if product is None:
        print(f"{product_code}: product not found")
        return

    print(
        f"{product_code}: {product['name']} | "
        f"₹{product['price']:.2f} | stock={product['stock']}"
    )


def sell_product(product_code: str, quantity: int) -> bool:
    """Reduce stock when enough units are available."""
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    product = inventory.get(product_code)
    if product is None:
        return False
    if product["stock"] < quantity:
        print("Insufficient stock")
        return False

    product["stock"] -= quantity
    return True


if __name__ == "__main__":
    show_product("PEN-001")
    show_product("ERASER-099")

    if sell_product("PEN-001", 5):
        print("Sale completed")
    show_product("PEN-001")

    print("\nAll products:")
    for code, product in inventory.items():
        print(code, "→", product["name"], "(", product["stock"], "units )")
