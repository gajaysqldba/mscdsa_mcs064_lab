
"""
Problem: Implement a Queue (FIFO) using two Stacks (LIFO).
Logic:
- s1 (input stack): stores newly enqueued items.
- s2 (output stack): serves dequeued items in FIFO order.
- On dequeue/peek, if s2 is empty, pop all items from s1 and push them
  into s2 (reversing twice restores FIFO order). Then operate on s2.
"""

class QueueWithStacks:
    def __init__(self):
        self.s1 = []  # Input stack
        self.s2 = []  # Output stack

    def is_empty(self):
        return self.s1 == [] and self.s2 == []

    def enqueue(self, item):
        self.s1.append(item)

    def dequeue(self):
        if self.is_empty():
            return "Queue is empty"
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())
        return self.s2.pop()

    def display(self):
        print("Queue is:", self.s2[::-1] + self.s1)


# Testing the Queue
q = QueueWithStacks()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.display()

print("Dequeued:", q.dequeue())
q.enqueue(40)
q.display()
print("Dequeued:", q.dequeue())
q.display()