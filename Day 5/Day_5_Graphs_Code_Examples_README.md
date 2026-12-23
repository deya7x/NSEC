# Day 5 – Graphs, Applications and Mini-Project: Python Code Examples

These examples use only the Python standard library. Python 3.9+ is recommended.

## Files

| File | What it demonstrates | Run command |
|---|---|---|
| `Day_5_01_graph_representations.py` | Adjacency list, adjacency matrix, directed and weighted graphs | `python Day_5_01_graph_representations.py` |
| `Day_5_02_bfs_traversal.py` | Breadth-First Search using `collections.deque` | `python Day_5_02_bfs_traversal.py` |
| `Day_5_03_dfs_traversal.py` | Iterative DFS using a stack and recursive DFS | `python Day_5_03_dfs_traversal.py` |
| `Day_5_04_bfs_shortest_path.py` | Reconstruct a fewest-edge path using BFS | `python Day_5_04_bfs_shortest_path.py` |
| `Day_5_05_campus_navigation.py` | Interactive campus navigation mini-project | `python Day_5_05_campus_navigation.py` |
| `Day_5_06_social_network_connections.py` | Find a connection chain in a sample social network | `python Day_5_06_social_network_connections.py` |
| `Day_5_07_mini_project_starter.py` | Incomplete starter template for student implementation | `python Day_5_07_mini_project_starter.py` |

## Key ideas

- A graph contains **vertices** (entities) and **edges** (connections).
- An adjacency list stores each vertex's neighbours. It is usually a good default for sparse graphs.
- An adjacency matrix stores a table of pairwise connections and makes a direct edge check simple.
- BFS uses a **queue** and explores a graph level by level. In an unweighted graph, it can find a path with the fewest edges.
- DFS uses a **stack** (or recursion) and explores one branch deeply before backtracking.
- Traversal keeps a `visited` set to avoid revisiting vertices and looping forever on cyclic graphs.

## Campus Navigator mini-project

The complete version (`Day_5_05_campus_navigation.py`) uses a sample undirected campus map. It supports:

1. Displaying every location and its direct connections.
2. Finding a route from a start point to a destination.
3. Listing all available locations.

The route minimises the **number of road segments**, not physical distance. The graph is intentionally unweighted. A weighted shortest-distance route would require an additional algorithm such as Dijkstra's algorithm and is suitable as an optional extension, not a requirement for this introductory exercise.

## Suggested student tasks

1. Add a new building and connect it to two existing locations.
2. Add a disconnected location and observe how the route function responds.
3. Print the BFS traversal order from a selected starting vertex.
4. Implement DFS in the campus navigator.
5. Modify the graph to represent one-way walkways.
6. Add validation for a blank or unknown building name.

## Note

The campus and social-network data are illustrative teaching examples, not real maps or real user data.
