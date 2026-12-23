"""Day 5 – Find a shortest path in an unweighted graph using BFS.

Here, 'shortest' means the fewest edges / road segments, not the least distance.
Run: python Day_5_04_bfs_shortest_path.py
"""
from collections import deque


def shortest_path_bfs(graph, start, destination):
    if start not in graph or destination not in graph:
        raise ValueError("Start and destination must be vertices in the graph.")

    queue = deque([start])
    parent = {start: None}

    while queue:
        current = queue.popleft()
        if current == destination:
            break
        for neighbour in graph[current]:
            if neighbour not in parent:
                parent[neighbour] = current
                queue.append(neighbour)

    if destination not in parent:
        return None

    path = []
    current = destination
    while current is not None:
        path.append(current)
        current = parent[current]
    return list(reversed(path))


def main():
    campus = {
        "Main Gate": ["Library", "Canteen"],
        "Library": ["Main Gate", "Computer Lab", "Auditorium"],
        "Canteen": ["Main Gate", "Auditorium"],
        "Computer Lab": ["Library", "Hostel"],
        "Auditorium": ["Library", "Canteen", "Hostel"],
        "Hostel": ["Computer Lab", "Auditorium"],
    }
    start, destination = "Main Gate", "Hostel"
    path = shortest_path_bfs(campus, start, destination)
    if path:
        print(f"Fewest-road route from {start} to {destination}:")
        print(" -> ".join(path))
        print(f"Road segments: {len(path) - 1}")
    else:
        print("No route found.")


if __name__ == "__main__":
    main()
