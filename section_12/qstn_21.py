"""
Session-12 | Question 21
Problem: Implement a Binary Search Tree (BST) with iterative
insertion, search, and deletion operations.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        """Insert data iteratively following the BST rule."""
        new_node = Node(data)
        if self.root is None:
            self.root = new_node
            return

        curr = self.root
        while curr is not None:
            if data < curr.data:
                if curr.left is None:
                    curr.left = new_node
                    return
                curr = curr.left
            elif data > curr.data:
                if curr.right is None:
                    curr.right = new_node
                    return
                curr = curr.right
            else:
                return  # Duplicate value ignored

    def search(self, key):
        """Return True if key exists in the BST, else False."""
        curr = self.root
        while curr is not None:
            if key == curr.data:
                return True
            elif key < curr.data:
                curr = curr.left
            else:
                curr = curr.right
        return False

    def delete(self, key):
        """Delete key iteratively (handles 0, 1, and 2 children)."""
        parent = None
        curr = self.root

        # Step 1: Find the node to delete (and keep track of its parent)
        while curr is not None and curr.data != key:
            parent = curr
            if key < curr.data:
                curr = curr.left
            else:
                curr = curr.right

        if curr is None:
            return False  # Key not found

        # Step 2: Case 3 (2 children) -> replace with inorder successor
        if curr.left is not None and curr.right is not None:
            succ_parent = curr
            succ = curr.right
            while succ.left is not None:
                succ_parent = succ
                succ = succ.left

            curr.data = succ.data  # Copy successor value into curr
            # Now delete the successor node (guaranteed 0 or 1 child)
            parent = succ_parent
            curr = succ

        # Step 3: Case 1 (0 children) & Case 2 (1 child)
        child = curr.left if curr.left is not None else curr.right

        if parent is None:
            self.root = child  # Deleted node was the root
        elif parent.left == curr:
            parent.left = child
        else:
            parent.right = child

        return True

    def inorder(self, node):
        """Helper to verify BST stays sorted."""
        if node is None:
            return
        self.inorder(node.left)
        print(node.data, end=" ")
        self.inorder(node.right)


if __name__ == "__main__":
    bst = BST()
    for val in [50, 30, 70, 20, 40, 60, 80, 35]:
        bst.insert(val)

    print("Initial Inorder:", end=" ")
    bst.inorder(bst.root)
    print()

    print("Search 35:", bst.search(35))
    print("Search 99:", bst.search(99))

    bst.delete(30)  # Case 3: 2 children (replaced by 35)
    print("After deleting 30:", end=" ")
    bst.inorder(bst.root)
    print()

    bst.delete(20)  # Case 1: Leaf node
    print("After deleting 20:", end=" ")
    bst.inorder(bst.root)
    print()