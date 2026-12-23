class stack:
    def __init__(self):
        self.items =[]
    def isEmpty(self):
        return self.items == []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        if self.isEmpty():
            return "Stack is empty"
        return self.items.pop()
    def peek(self):
        if self.isEmpty():
            return "Stack is empty"
        return self.items[-1]

stack1= stack()
stack1.push(1)
print(stack1.peek())
stack1.push(2)
print(stack1.peek())
stack1.pop()
print(stack1.peek())
stack1.pop()
print(stack1.peek())
    