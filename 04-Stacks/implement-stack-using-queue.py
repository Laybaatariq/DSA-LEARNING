
from collections import deque

class StackUsingQueue:

    def __init__(self):
        self.queue = deque()

    # Add element to stack
    def push(self, value):
        self.queue.append(value)

        # Move previous elements behind the new element
        for i in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())

    # Remove top element
    def pop(self):
        if not self.queue:
            return "Stack is empty"

        return self.queue.popleft()

    # Return top element without removing it
    def top(self):
        if not self.queue:
            return "Stack is empty"

        return self.queue[0]

    # Check if stack is empty
    def is_empty(self):
        return len(self.queue) == 0


# Testing
stack = StackUsingQueue()

stack.push(10)
stack.push(20)
stack.push(30)

print("Top:", stack.top())
print("Popped:", stack.pop())
print("Top after pop:", stack.top())

