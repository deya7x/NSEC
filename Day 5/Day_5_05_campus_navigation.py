"""Mini-project: Campus Navigator using an adjacency-list graph and BFS.

Features:
- Display campus locations and direct connections
- Find a route with the fewest road segments using BFS
- Handle invalid locations and disconnected routes

Run: python Day_5_05_campus_navigation.py
"""
from collections import deque


class CampusMap:
    def __init__(self):
        self.graph = {}

    def add_location(self, name):
        name = name.strip()
        if not name:
            raise ValueError("Location name cannot be empty.")
        self.graph.setdefault(name, [])

    def add_road(self, first, second):
        self.add_location(first)
        self.add_location(second)
        if second not in self.graph[first]:
            self.graph[first].append(second)
        if first not in self.graph[second]:
            self.graph[second].append(first)

    def show_map(self):
        print("\nCAMPUS CONNECTIONS")
        for location in sorted(self.graph):
            neighbours = ", ".join(self.graph[location]) or "No direct connections"
            print(f"{location}: {neighbours}")

    def shortest_route(self, start, destination):
        if start not in self.graph:
            raise ValueError(f"Unknown starting location: {start}")
        if destination not in self.graph:
            raise ValueError(f"Unknown destination: {destination}")

        queue = deque([start])
        parent = {start: None}
        while queue:
            current = queue.popleft()
            if current == destination:
                break
            for neighbour in self.graph[current]:
                if neighbour not in parent:
                    parent[neighbour] = current
                    queue.append(neighbour)

        if destination not in parent:
            return None

        route = []
        current = destination
        while current is not None:
            route.append(current)
            current = parent[current]
        return route[::-1]


def build_sample_campus():
    campus = CampusMap()
    roads = [
        ("Main Gate", "Library"),
        ("Main Gate", "Canteen"),
        ("Library", "Computer Lab"),
        ("Library", "Auditorium"),
        ("Canteen", "Auditorium"),
        ("Computer Lab", "Hostel"),
        ("Auditorium", "Hostel"),
        ("Hostel", "Sports Ground"),
    ]
    for first, second in roads:
        campus.add_road(first, second)
    return campus


def main():
    campus = build_sample_campus()
    print("CAMPUS NAVIGATOR")
    while True:
        print("\n1. Show campus map\n2. Find route\n3. List locations\n0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            campus.show_map()
        elif choice == "2":
            start = input("Start location: ").strip()
            destination = input("Destination: ").strip()
            try:
                route = campus.shortest_route(start, destination)
                if route is None:
                    print("No route exists between those locations.")
                else:
                    print("Route:", " -> ".join(route))
                    print("Road segments:", len(route) - 1)
            except ValueError as error:
                print("Input error:", error)
        elif choice == "3":
            print("Available locations:", ", ".join(sorted(campus.graph)))
        elif choice == "0":
            print("Thank you for using Campus Navigator.")
            break
        else:
            print("Please choose 1, 2, 3 or 0.")


if __name__ == "__main__":
    main()
