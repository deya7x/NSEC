"""Day 4: Linear search and binary search."""
from __future__ import annotations


def linear_search(items: list[int], target: int) -> int:
    """Return the first matching index, or -1. Works on unsorted data. O(n)."""
    for index, item in enumerate(items):
        if item == target:
            return index
    return -1


def binary_search(sorted_items: list[int], target: int) -> int:
    """Return a matching index, or -1. Input MUST already be sorted. O(log n)."""
    low, high = 0, len(sorted_items) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_items[mid] == target:
            return mid
        if sorted_items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def main() -> None:
    product_codes = ["P-104", "P-205", "P-319", "P-411", "P-520"]
    query = "P-411"
    print("Linear search:", linear_search(product_codes, query))

    # Binary search needs sorted input. For strings, sorting is lexicographic.
    sorted_codes = sorted(product_codes)
    print("Sorted codes:", sorted_codes)
    print("Binary search:", binary_search(sorted_codes, query))

    # Edge cases
    print("Missing item:", binary_search(sorted_codes, "P-999"))
    print("Empty collection:", binary_search([], "P-104"))


if __name__ == "__main__":
    main()
