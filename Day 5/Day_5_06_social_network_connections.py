"""Social network example: find the connection chain between two people using BFS.

Each vertex is a person; each undirected edge represents a friendship.
Run: python Day_5_06_social_network_connections.py
"""
from collections import deque


class SocialNetwork:
    def __init__(self):
        self.friends = {}

    def add_person(self, name):
        name = name.strip()
        if not name:
            raise ValueError("Person's name cannot be empty.")
        self.friends.setdefault(name, set())

    def add_friendship(self, person_a, person_b):
        self.add_person(person_a)
        self.add_person(person_b)
        if person_a == person_b:
            raise ValueError("A person cannot be connected as their own friend.")
        self.friends[person_a].add(person_b)
        self.friends[person_b].add(person_a)

    def connection_chain(self, start, destination):
        if start not in self.friends or destination not in self.friends:
            raise ValueError("Both people must exist in the network.")
        queue = deque([start])
        parent = {start: None}
        while queue:
            current = queue.popleft()
            if current == destination:
                break
            for friend in sorted(self.friends[current]):
                if friend not in parent:
                    parent[friend] = current
                    queue.append(friend)
        if destination not in parent:
            return None
        chain = []
        current = destination
        while current is not None:
            chain.append(current)
            current = parent[current]
        return chain[::-1]


def build_sample_network():
    network = SocialNetwork()
    links = [("Asha", "Ravi"), ("Asha", "Neha"), ("Ravi", "Kabir"),
             ("Neha", "Ishita"), ("Kabir", "Arjun"), ("Ishita", "Arjun")]
    for a, b in links:
        network.add_friendship(a, b)
    return network


def main():
    network = build_sample_network()
    print("People:", ", ".join(sorted(network.friends)))
    first = input("First person (default Asha): ").strip() or "Asha"
    second = input("Second person (default Arjun): ").strip() or "Arjun"
    try:
        chain = network.connection_chain(first, second)
        if chain is None:
            print(f"No connection chain found between {first} and {second}.")
        else:
            print("Connection chain:", " -> ".join(chain))
            print("Friendship links apart:", len(chain) - 1)
    except ValueError as error:
        print("Input error:", error)


if __name__ == "__main__":
    main()
