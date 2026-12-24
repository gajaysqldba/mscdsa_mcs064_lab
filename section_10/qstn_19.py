"""
Session-10 | Question 19
Problem: Recursive Preorder, Inorder, and Postorder traversals of a Binary Tree.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def preorder(node):
    """Root -> Left -> Right"""
    if node is None:
        return
    print(node.data, end=" ")
    preorder(node.left)
    preorder(node.right)


def inorder(node):
    """Left -> Root -> Right"""
    if node is None:
        return
    inorder(node.left)
    print(node.data, end=" ")
    inorder(node.right)


def postorder(node):
    """Left -> Right -> Root"""
    if node is None:
        return
    postorder(node.left)
    postorder(node.right)
    print(node.data, end=" ")


if __name__ == "__main__":
    # Build the 5-node tree:
    #       1
    #      / \
    #     2   3
    #    / \
    #   4   5
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)

    print("Preorder  (Root-Left-Right):", end=" ")
    preorder(root)
    print()

    print("Inorder   (Left-Root-Right):", end=" ")
    inorder(root)
    print()

    print("Postorder (Left-Right-Root):", end=" ")
    postorder(root)
    print()