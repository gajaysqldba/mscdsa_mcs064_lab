class Deque:
    def __init__(self):
        self.items = []
    def is_empty(self):
        return self.items == []

    def insert_at_front(self, item):
        self.items.insert(0, item)

    def insert_at_rear(self, item):
        self.items.append(item)

    def delete_at_front(self):
        if self.is_empty():
            return "Deque is empty"
        return self.items.pop(0)

    def delete_at_rear(self):
        if self.is_empty():
            return "Deque is empty"
        return self.items.pop()

    def display(self):
        return self.items


# Testing the Deque
dq = Deque()
dq.insert_at_rear(10)
dq.insert_at_rear(20)
dq.insert_at_front(5)
print("Deque:", dq.display())

print("Deleted from front:", dq.delete_at_front())
print("Deleted from rear:", dq.delete_at_rear())
print("Deque:", dq.display())