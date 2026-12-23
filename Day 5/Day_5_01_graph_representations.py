"""Day 5 – Graph representations: adjacency list and adjacency matrix.

Run: python Day_5_01_graph_representations.py
Uses only the Python standard library.
"""


def build_adjacency_list(vertices, edges, directed=False):
    graph = {vertex: [] for vertex in vertices}
    for start, end in edges:
        graph.setdefault(start, []).append(end)
        graph.setdefault(end, [])
        if not directed:
            graph[end].append(start)
    return graph


def build_adjacency_matrix(vertices, edges, directed=False):
    index = {vertex: i for i, vertex in enumerate(vertices)}
    matrix = [[0 for _ in vertices] for _ in vertices]
    for start, end in edges:
        matrix[index[start]][index[end]] = 1
        if not directed:
            matrix[index[end]][index[start]] = 1
    return matrix


def build_weighted_adjacency_list(edges, directed=False):
    """Build a weighted graph as {vertex: {neighbor: weight}}."""
    graph = {}
    for start, end, weight in edges:
        graph.setdefault(start, {})[end] = weight
        graph.setdefault(end, {})
        if not directed:
            graph[end][start] = weight
    return graph


def print_matrix(vertices, matrix):
    print("     " + "  ".join(f"{v:>3}" for v in vertices))
    for vertex, row in zip(vertices, matrix):
        print(f"{vertex:>3}  " + "  ".join(f"{value:>3}" for value in row))


def main():
    buildings = ["Gate", "Library", "Lab", "Canteen"]
    roads = [("Gate", "Library"), ("Gate", "Canteen"),
             ("Library", "Lab"), ("Lab", "Canteen")]

    print("UNDIRECTED, UNWEIGHTED CAMPUS GRAPH")
    adjacency_list = build_adjacency_list(buildings, roads)
    for building, neighbours in adjacency_list.items():
        print(f"{building}: {neighbours}")

    print("\nAdjacency matrix (1 = connected, 0 = no direct connection):")
    print_matrix(buildings, build_adjacency_matrix(buildings, roads))

    print("\nWEIGHTED GRAPH (distance in metres)")
    weighted_roads = [("Gate", "Library", 120), ("Gate", "Canteen", 80),
                      ("Library", "Lab", 60)]
    print(build_weighted_adjacency_list(weighted_roads))

    print("\nDIRECTED GRAPH (one-way links)")
    print(build_adjacency_list(["A", "B", "C"], [("A", "B"), ("B", "C")], directed=True))


if __name__ == "__main__":
    main()
