"""
Session-9 | Question 17
Problem: Implement a Doubly Linked List with insertion, deletion,
and forward/backward traversal.
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, item):
        new_node = Node(item)
        if self.head is not None:
            new_node.next = self.head
            self.head.prev = new_node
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
        new_node.prev = curr

    def delete(self, key):
        if self.head is None:
            return "The list is empty"

        # Case 1: Deleting the head node
        if self.head.data == key:
            self.head = self.head.next
            if self.head is not None:
                self.head.prev = None
            return

        # Case 2: Deleting a middle or tail node
        curr = self.head
        while curr.next is not None and curr.next.data != key:
            curr = curr.next
        if curr.next is None:
            return f"{key} not found"

        target = curr.next
        curr.next = target.next
        if target.next is not None:
            target.next.prev = curr

    def display_forward(self):
        curr = self.head
        while curr is not None:
            print(curr.data, end=" <-> ")
            curr = curr.next
        print("None")

    def display_backward(self):
        if self.head is None:
            print("None")
            return
        curr = self.head
        while curr.next is not None:
            curr = curr.next
        while curr is not None:
            print(curr.data, end=" <-> ")
            curr = curr.prev
        print("None")


if __name__ == "__main__":
    dll = DoublyLinkedList()
    dll.insert_at_beginning(20)
    dll.insert_at_beginning(10)
    dll.insert_at_end(30)
    dll.insert_at_end(40)

    print("Forward:")
    dll.display_forward()
    print("Backward:")
    dll.display_backward()

    dll.delete(10)  # Delete head
    dll.delete(30)  # Delete middle
    print("After deleting 10 and 30 (Forward):")
    dll.display_forward()
    print("After deleting 10 and 30 (Backward):")
    dll.display_backward()