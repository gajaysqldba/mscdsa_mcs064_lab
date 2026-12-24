"""
Session-11 | Question 20
Problem: Non-recursive (iterative) Preorder, Inorder, and Postorder
traversals of a Binary Tree using explicit stacks.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def preorder_iterative(root):
    """Root -> Left -> Right"""
    if root is None:
        return

    stack = [root]
    while stack:
        curr = stack.pop()
        print(curr.data, end=" ")

        if curr.right is not None:
            stack.append(curr.right)
        if curr.left is not None:
            stack.append(curr.left)


def inorder_iterative(root):
    """Left -> Root -> Right"""
    stack = []
    curr = root

    while curr is not None or stack:
        while curr is not None:
            stack.append(curr)
            curr = curr.left

        curr = stack.pop()
        print(curr.data, end=" ")
        curr = curr.right


def postorder_iterative(root):
    """Left -> Right -> Root (using two stacks)"""
    if root is None:
        return

    stack1 = [root]
    stack2 = []

    while stack1:
        curr = stack1.pop()
        stack2.append(curr)

        if curr.left is not None:
            stack1.append(curr.left)
        if curr.right is not None:
            stack1.append(curr.right)

    while stack2:
        print(stack2.pop().data, end=" ")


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

    print("Iterative Preorder  (Root-Left-Right):", end=" ")
    preorder_iterative(root)
    print()

    print("Iterative Inorder   (Left-Root-Right):", end=" ")
    inorder_iterative(root)
    print()

    print("Iterative Postorder (Left-Right-Root):", end=" ")
    postorder_iterative(root)
    print()