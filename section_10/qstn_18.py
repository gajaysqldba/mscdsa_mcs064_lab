"""
Session-10 | Question 18
Problem: Implement a Binary Tree with level-order insertion.
"""

from collections import deque


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, data):
        """Insert a node in the first empty spot (level-order, left to right)."""
        new_node = Node(data)

        # Edge case: tree is empty
        if self.root is None:
            self.root = new_node
            return

        # Line -> Pop -> Check -> Push
        q = deque([self.root])
        while q:
            curr = q.popleft()

            if curr.left is None:
                curr.left = new_node
                return
            q.append(curr.left)

            if curr.right is None:
                curr.right = new_node
                return
            q.append(curr.right)

    def display_level_order(self):
        """Print all nodes level by level using the same queue pattern."""
        if self.root is None:
            print("Tree is empty")
            return

        q = deque([self.root])
        while q:
            curr = q.popleft()
            print(curr.data, end=" ")

            if curr.left is not None:
                q.append(curr.left)
            if curr.right is not None:
                q.append(curr.right)
        print()


if __name__ == "__main__":
    bt = BinaryTree()
    for value in [10, 20, 30, 40, 50, 60]:
        bt.insert(value)

    print("Binary Tree (Level Order):")
    bt.display_level_order()