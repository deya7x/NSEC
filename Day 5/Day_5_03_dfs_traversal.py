"""Day 5 – Depth-First Search (DFS), iterative and recursive versions.

Run: python Day_5_03_dfs_traversal.py
"""


def dfs_iterative(graph, start):
    if start not in graph:
        raise ValueError(f"Unknown starting vertex: {start}")

    visited = set()
    stack = [start]
    order = []

    while stack:
        current = stack.pop()
        if current in visited:
            continue
        visited.add(current)
        order.append(current)
        # Reverse keeps the left-to-right order intuitive for this sample.
        for neighbour in reversed(graph[current]):
            if neighbour not in visited:
                stack.append(neighbour)
    return order


def dfs_recursive(graph, start):
    if start not in graph:
        raise ValueError(f"Unknown starting vertex: {start}")

    visited = set()
    order = []

    def visit(vertex):
        visited.add(vertex)
        order.append(vertex)
        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visit(neighbour)

    visit(start)
    return order


def main():
    network = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }
    print("Iterative DFS:", " -> ".join(dfs_iterative(network, "A")))
    print("Recursive DFS:", " -> ".join(dfs_recursive(network, "A")))


if __name__ == "__main__":
    main()
