"""Optional extension: use a heap to retrieve the smallest values."""
from __future__ import annotations
import heapq


def smallest_k(values: list[int], k: int) -> list[int]:
    if not 0 <= k <= len(values):
        raise ValueError("k must be between 0 and the number of values")
    return heapq.nsmallest(k, values)


def main() -> None:
    scores = [82, 95, 61, 88, 73, 99, 68]
    print("Scores:", scores)
    print("Top 3 scores:", sorted(scores, reverse=True)[:3])
    print("Three smallest scores:", smallest_k(scores, 3))


if __name__ == "__main__":
    main()
