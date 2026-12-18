"""Inventory lookup using Python's dictionary (hash map).

Run:
    python inventory_hash_map.py
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Optional


@dataclass
class Product:
    sku: str
    name: str
    quantity: int
    unit_price: float


class Inventory:
    """Stores products by unique SKU for fast average-case lookup."""

    def __init__(self) -> None:
        self._products: dict[str, Product] = {}

    def add_product(self, product: Product) -> None:
        if product.sku in self._products:
            raise ValueError(f"SKU {product.sku!r} already exists. Use update_product instead.")
        if product.quantity < 0 or product.unit_price < 0:
            raise ValueError("Quantity and price cannot be negative.")
        self._products[product.sku] = product

    def get_product(self, sku: str) -> Optional[Product]:
        """Dictionary key lookup: O(1) average case."""
        return self._products.get(sku)

    def update_quantity(self, sku: str, new_quantity: int) -> bool:
        if new_quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        product = self._products.get(sku)
        if product is None:
            return False
        product.quantity = new_quantity
        return True

    def remove_product(self, sku: str) -> bool:
        return self._products.pop(sku, None) is not None

    def show_all(self) -> None:
        if not self._products:
            print("Inventory is empty.")
            return
        print("SKU       PRODUCT                  QTY     UNIT PRICE")
        print("-" * 58)
        for product in self._products.values():
            print(f"{product.sku:<9} {product.name:<24} {product.quantity:<7} ₹{product.unit_price:.2f}")


def main() -> None:
    stock = Inventory()
    stock.add_product(Product("KB101", "Wireless Keyboard", 18, 1299.00))
    stock.add_product(Product("MS204", "Optical Mouse", 35, 499.00))
    stock.add_product(Product("HD330", "External SSD 1TB", 7, 6499.00))

    print("CURRENT INVENTORY")
    stock.show_all()

    print("\nLOOKUP BY SKU")
    sku_to_find = "MS204"
    product = stock.get_product(sku_to_find)
    if product:
        print(f"Found {product.name}: {product.quantity} in stock at ₹{product.unit_price:.2f}")
    else:
        print(f"No product found for SKU {sku_to_find}")

    print("\nUPDATE STOCK")
    stock.update_quantity("MS204", 28)
    print("Updated product:", stock.get_product("MS204"))

    print("\nUNKNOWN SKU")
    print("Lookup result:", stock.get_product("XX999"))


if __name__ == "__main__":
    main()
