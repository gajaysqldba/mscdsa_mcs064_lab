class QueueWithList:
    def __init__(self):
        self.items = []
    def is_empty(self):
        return self.items ==[]
    def enqueue(self, item):
        return self.items.append(item)
    def dequeue(self):
        return self.items.pop(0) if not self.is_empty() else "Queue is empty"
    def display(self):
        print("Queue:", self.items)

queue1 = QueueWithList()
queue1.enqueue(10)
queue1.enqueue(20)
queue1.display()
print("Dequeued:", queue1.dequeue())
queue1.display()