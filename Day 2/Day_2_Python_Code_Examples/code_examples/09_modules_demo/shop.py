"""Import and use a function from a module in the same folder."""

from discount_utils import apply_discount


def main() -> None:
    bill_amount = 850.00
    payable = apply_discount(bill_amount, rate=0.15)
    print(f"Original bill: ₹{bill_amount:.2f}")
    print(f"After 15% discount: ₹{payable:.2f}")


if __name__ == "__main__":
    main()
