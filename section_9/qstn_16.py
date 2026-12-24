"""
Session-9 | Question 16
Problem: Implement a Singly Linked List with insertion, deletion, and traversal.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, item):
        new_node = Node(item)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, item):
        new_node = Node(item)
        if self.head is None:
            self.head = new_node
            return
        curr = self.head
        while curr.next is not None:
            curr = curr.next
        curr.next = new_node

    def delete(self, key):
        if self.head is None:
            return "The list is empty"
        if self.head.data == key:
            self.head = self.head.next
            return
        curr = self.head
        while curr.next is not None and curr.next.data != key:
            curr = curr.next
        if curr.next is None:
            return f"{key} not found in list"
        curr.next = curr.next.next

    def traverse(self):
        curr = self.head
        while curr is not None:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")


if __name__ == "__main__":
    sll = SinglyLinkedList()
    sll.insert_at_beginning(20)
    sll.insert_at_beginning(10)
    sll.insert_at_end(30)
    sll.insert_at_end(40)
    print("Initial list:")
    sll.traverse()

    sll.delete(10)  # Delete head
    print("After deleting 10:")
    sll.traverse()

    sll.delete(30)  # Delete middle node
    print("After deleting 30:")
    sll.traverse()