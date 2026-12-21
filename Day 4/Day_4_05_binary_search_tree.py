"""Day 4: Binary Search Tree (BST) storing unique integer keys."""
from __future__ import annotations
from dataclasses import dataclass


@dataclass
class Node:
    key: int
    left: "Node | None" = None
    right: "Node | None" = None


class BinarySearchTree:
    def __init__(self) -> None:
        self.root: Node | None = None

    def insert(self, key: int) -> None:
        def add(node: Node | None) -> Node:
            if node is None:
                return Node(key)
            if key < node.key:
                node.left = add(node.left)
            elif key > node.key:
                node.right = add(node.right)
            # Duplicate keys are ignored in this teaching implementation.
            return node

        self.root = add(self.root)

    def search(self, key: int) -> bool:
        current = self.root
        while current is not None:
            if key == current.key:
                return True
            current = current.left if key < current.key else current.right
        return False

    def inorder(self) -> list[int]:
        result: list[int] = []

        def visit(node: Node | None) -> None:
            if node is None:
                return
            visit(node.left)
            result.append(node.key)
            visit(node.right)

        visit(self.root)
        return result

    def preorder(self) -> list[int]:
        result: list[int] = []

        def visit(node: Node | None) -> None:
            if node is None:
                return
            result.append(node.key)
            visit(node.left)
            visit(node.right)

        visit(self.root)
        return result

    def postorder(self) -> list[int]:
        result: list[int] = []

        def visit(node: Node | None) -> None:
            if node is None:
                return
            visit(node.left)
            visit(node.right)
            result.append(node.key)

        visit(self.root)
        return result


def main() -> None:
    tree = BinarySearchTree()
    for value in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(value)
    print("Inorder (sorted):", tree.inorder())
    print("Preorder:", tree.preorder())
    print("Postorder:", tree.postorder())
    print("Search 60:", tree.search(60))
    print("Search 99:", tree.search(99))


if __name__ == "__main__":
    main()
