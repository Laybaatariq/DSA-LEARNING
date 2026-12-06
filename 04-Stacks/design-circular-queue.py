
class MyCircularQueue:

    def __init__(self, k):
        # Maximum capacity of the circular queue
        self.size = k

        # Create an array of fixed size
        self.queue = [None] * k

        # -1 means queue is initially empty
        self.front = -1
        self.rear = -1

    def enQueue(self, value):

        # Check if queue is already full
        if self.isFull():
            return False

        # If inserting the first element,
        # front should point to index 0
        if self.isEmpty():
            self.front = 0

        # Move rear one step forward
        # Modulo (%) brings rear back to index 0
        # when it reaches the last index
        self.rear = (self.rear + 1) % self.size

        # Insert the new value at rear position
        self.queue[self.rear] = value

        return True

    def deQueue(self):

        # Cannot delete from an empty queue
        if self.isEmpty():
            return False

        # If front and rear are equal,
        # only one element is present
        if self.front == self.rear:

            # Reset both pointers
            self.front = -1
            self.rear = -1

        else:
            # Move front one step forward circularly
            self.front = (self.front + 1) % self.size

        return True

    def Front(self):

        # Return -1 if queue is empty
        if self.isEmpty():
            return -1

        # Return element at front index
        return self.queue[self.front]

    def Rear(self):

        # Return -1 if queue is empty
        if self.isEmpty():
            return -1

        # Return element at rear index
        return self.queue[self.rear]

    def isEmpty(self):

        # Queue is empty when front is -1
        return self.front == -1

    def isFull(self):

        # If next rear position reaches front,
        # there is no empty space left
        return (self.rear + 1) % self.size == self.front


# ---------------- TESTING ----------------

cq = MyCircularQueue(3)

# Insert three elements
print(cq.enQueue(10))
print(cq.enQueue(20))
print(cq.enQueue(30))

# Display first and last elements
print("Front:", cq.Front())
print("Rear:", cq.Rear())

# Remove the front element
print("Dequeue:", cq.deQueue())

# Insert another element using the empty circular space
print("Enqueue 40:", cq.enQueue(40))

print("Front:", cq.Front())
print("Rear:", cq.Rear())
