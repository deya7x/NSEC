"""Starter template for the Day 5 mini-project.

Student task:
1. Add the missing methods marked TODO.
2. Store campus locations and roads in an adjacency list.
3. Implement BFS to return a route with the fewest road segments.
4. Add a menu and test invalid/disconnected locations.

Run: python Day_5_07_mini_project_starter.py
"""
from collections import deque


class Graph:
    def __init__(self):
        self.adjacency = {}

    def add_vertex(self, vertex):
        """TODO: add a vertex if it is not already present."""
        raise NotImplementedError

    def add_edge(self, vertex_a, vertex_b):
        """TODO: add an undirected edge in both adjacency lists."""
        raise NotImplementedError

    def bfs_path(self, start, target):
        """TODO: use a queue and parent dictionary to return the route."""
        raise NotImplementedError


def main():
    graph = Graph()
    # TODO: create locations and connect them.
    # Example: graph.add_edge("Main Gate", "Library")
    print("Complete the TODO methods, then build your own campus map.")


if __name__ == "__main__":
    main()
