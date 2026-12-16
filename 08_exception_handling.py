"""Day 2 example 8: validate input and handle common exceptions."""


def parse_quantity(raw_value: str) -> int:
    """Convert text to a positive whole-number quantity."""
    try:
        quantity = int(raw_value)
    except ValueError as error:
        raise ValueError("Quantity must be a whole number, e.g. 5") from error

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")
    return quantity


def main() -> None:
    test_values = ["5", "five", "0", "-3"]

    for raw in test_values:
        try:
            quantity = parse_quantity(raw)
        except ValueError as error:
            print(f"Input {raw!r} rejected: {error}")
        else:
            print(f"Input {raw!r} accepted: {quantity}")
        finally:
            print("Validation attempt complete.")


if __name__ == "__main__":
    main()
