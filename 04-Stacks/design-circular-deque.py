
class MyCircularDeque:

    def __init__(self, k):

        # Maximum capacity of deque
        self.size = k

        # Fixed-size array to store elements
        self.deque = [None] * k

        # Initially deque is empty
        self.front = -1
        self.rear = -1

    def insertFront(self, value):

        # Check whether deque is full
        if self.isFull():
            return False

        # If deque is empty, both pointers start at 0
        if self.isEmpty():
            self.front = 0
            self.rear = 0

        else:
            # Move front one step backward
            # Adding size prevents a negative index
            # Modulo makes the movement circular
            self.front = (self.front - 1 + self.size) % self.size

        # Insert value at the new front position
        self.deque[self.front] = value

        return True

    def insertLast(self, value):

        # Check whether deque is full
        if self.isFull():
            return False

        # Handle the first insertion
        if self.isEmpty():
            self.front = 0
            self.rear = 0

        else:
            # Move rear one step forward circularly
            self.rear = (self.rear + 1) % self.size

        # Insert value at rear position
        self.deque[self.rear] = value

        return True

    def deleteFront(self):

        # Cannot delete from an empty deque
        if self.isEmpty():
            return False

        # If only one element exists,
        # reset both pointers
        if self.front == self.rear:
            self.front = -1
            self.rear = -1

        else:
            # Move front one step forward circularly
            self.front = (self.front + 1) % self.size

        return True

    def deleteLast(self):

        # Cannot delete from an empty deque
        if self.isEmpty():
            return False

        # If only one element exists,
        # reset both pointers
        if self.front == self.rear:
            self.front = -1
            self.rear = -1

        else:
            # Move rear one step backward circularly
            # Adding size prevents a negative index
            self.rear = (self.rear - 1 + self.size) % self.size

        return True

    def getFront(self):

        # Return -1 if deque is empty
        if self.isEmpty():
            return -1

        # Return front element
        return self.deque[self.front]

    def getRear(self):

        # Return -1 if deque is empty
        if self.isEmpty():
            return -1

        # Return rear element
        return self.deque[self.rear]

    def isEmpty(self):

        # Front remains -1 when deque is empty
        return self.front == -1

    def isFull(self):

        # Next rear position cannot overlap front
        return (self.rear + 1) % self.size == self.front


# ---------------- TESTING ----------------

dq = MyCircularDeque(3)

# Insert elements from rear
print(dq.insertLast(10))
print(dq.insertLast(20))

# Insert an element from front
print(dq.insertFront(30))

print("Front:", dq.getFront())
print("Rear:", dq.getRear())

# Delete element from front
print("Delete Front:", dq.deleteFront())

# Display updated front and rear
print("Front:", dq.getFront())
print("Rear:", dq.getRear())
