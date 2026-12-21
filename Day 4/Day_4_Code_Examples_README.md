# Day 4 — Algorithms, Searching, Sorting, Trees and Heaps

These examples use only the Python standard library. Python 3.10+ is recommended.

## Files

| File | Concepts |
|---|---|
| `01_complexity_examples.py` | O(1), O(n), O(n²); count operations rather than trusting noisy timings |
| `02_search_algorithms.py` | Linear search and binary search; sorted-input requirement |
| `03_sorting_algorithms.py` | Bubble, selection, insertion, merge sort; `sorted()` and `key=` |
| `04_recursion_examples.py` | Base case, recursive case, factorial, Fibonacci, memoization |
| `05_binary_search_tree.py` | Node, insertion, search, inorder/preorder/postorder traversal |
| `06_heaps_priority_queue.py` | Min-heap, `heapq`, hospital triage and task priority |
| `07_heap_sort_demo.py` | Heap-based selection of smallest k values (extension) |

## Run

Open a terminal in this folder and run a file, for example:

```bash
python 02_search_algorithms.py
python 03_sorting_algorithms.py
python 05_binary_search_tree.py
python 06_heaps_priority_queue.py
```

No `pip install` is necessary.

## Suggested classroom flow

1. Run `01_complexity_examples.py` and ask students to predict the pair counts for n=10 and n=20.
2. Run the search examples. Change the target, and try binary search on an unsorted list to explain why sorted order is a precondition.
3. In the sorting example, change the input list and trace the first two passes of bubble sort or insertion sort by hand.
4. Compare `fibonacci_naive(20)` with the cached version at a small n; discuss repeated subproblems.
5. Build the BST with a different insertion order and compare its traversals.
6. Add patients with different urgency values to the heap-based triage queue. Explain that a heap is not a fully sorted list; it only guarantees the root is the highest-priority item.

## Important teaching notes

- Big-O describes how resource use grows with input size; it is not a direct measurement in seconds.
- Binary search requires sorted data and is most natural when indexed access is efficient.
- Bubble, selection and insertion sort are typically O(n²) in average/worst cases; merge sort is O(n log n) and uses extra memory.
- A plain BST can become skewed. Its operations are O(log n) when reasonably balanced, but O(n) in the worst case.
- Python's `heapq` implements a min-heap. For max-priority behavior, reverse the priority or use negative numeric priorities.
- The hospital urgency mapping is a teaching simulation, not a real clinical triage protocol.
