"""Day 5 – Breadth-First Search (BFS) traversal.

BFS explores neighbours level by level using a queue.
Run: python Day_5_02_bfs_traversal.py
"""
from collections import deque


def bfs(graph, start):
    if start not in graph:
        raise ValueError(f"Unknown starting vertex: {start}")

    visited = {start}
    queue = deque([start])
    order = []

    while queue:
        current = queue.popleft()
        order.append(current)
        for neighbour in graph[current]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


def main():
    campus = {
        "Gate": ["Library", "Canteen"],
        "Library": ["Gate", "Computer Lab", "Auditorium"],
        "Canteen": ["Gate", "Auditorium"],
        "Computer Lab": ["Library", "Hostel"],
        "Auditorium": ["Library", "Canteen", "Hostel"],
        "Hostel": ["Computer Lab", "Auditorium"],
    }
    print("BFS starting at Gate:")
    print(" -> ".join(bfs(campus, "Gate")))


if __name__ == "__main__":
    main()
