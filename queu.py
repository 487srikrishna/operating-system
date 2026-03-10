class Queue:
    def __init__(self):
        self.q = []

    def enqueue(self, val):
        self.q.append(val)
        print("Enqueue:", val)

    def dequeue(self):
        if not self.q:
            print("Queue is empty! Cannot dequeue.")
        else:
            print("Dequeue:", self.q.pop(0))

    def peek(self):
        if self.q:
            print("Front element:", self.q[0])
        else:
            print("Queue is empty!")

    def size(self):
        print("Queue size:", len(self.q))

    def display(self):
        print("Queue element:", self.q if self.q else "Queue is empty!")


q = Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

q.display()
q.dequeue()
q.peek()
q.size()
q.display()
q.dequeue()
q.dequeue()
q.dequeue()
