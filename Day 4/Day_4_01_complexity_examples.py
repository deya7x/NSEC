"""Day 4: Demonstrating algorithm growth patterns.

The examples count operations instead of relying on noisy wall-clock timing.
Run: python 01_complexity_examples.py
"""
from __future__ import annotations


def constant_lookup(values: list[int], index: int) -> int:
    """O(1): one indexed access (assuming a valid index)."""
    return values[index]


def linear_search_count(values: list[int], target: int) -> tuple[int, int]:
    """O(n): return (index, comparisons)."""
    comparisons = 0
    for index, value in enumerate(values):
        comparisons += 1
        if value == target:
            return index, comparisons
    return -1, comparisons


def all_pairs_count(values: list[int]) -> int:
    """O(n^2): count how many pairs a nested loop visits."""
    visits = 0
    for _left in values:
        for _right in values:
            visits += 1
    return visits


def main() -> None:
    data = list(range(1, 11))
    print("Data:", data)
    print("Constant-time lookup at index 5:", constant_lookup(data, 5))
    print("Linear search for 9:", linear_search_count(data, 9))
    print("Pair visits for n=10:", all_pairs_count(data))
    print("Pair visits for n=20:", all_pairs_count(list(range(20))))
    print("Notice: doubling n roughly quadruples an n-squared workload.")


if __name__ == "__main__":
    main()
