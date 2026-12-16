"""Day 2 example 1: string cleaning and basic validation.

Run: python 01_string_cleaning.py
"""


def normalise_email(raw_email: str) -> str:
    """Trim surrounding spaces and convert an email-like string to lowercase."""
    return raw_email.strip().lower()


def looks_like_email(email: str) -> bool:
    """Perform a deliberately simple format check for teaching purposes.

    This is not production-grade email validation.
    """
    if "@" not in email:
        return False
    local_part, _, domain_part = email.partition("@")
    return bool(local_part and "." in domain_part and not domain_part.startswith("."))


def main() -> None:
    raw_email = "  Student.Name@College.EDU  "
    email = normalise_email(raw_email)

    print("Original :", repr(raw_email))
    print("Cleaned  :", email)
    print("Looks valid:", looks_like_email(email))

    product_code = "  inv-2048  "
    print("Product code:", product_code.strip().upper())
    print("Name parts:", "Python Programming".split())
    print("Slug:", "Python Programming".lower().replace(" ", "-"))


if __name__ == "__main__":
    main()
