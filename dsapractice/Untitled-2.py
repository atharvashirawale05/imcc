class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Enqueue
    def enqueue(self, data):
        newnode = Node(data)

        if self.rear is None:
            self.front = self.rear = newnode
        else:
            self.rear.next = newnode
            self.rear = newnode

    # Dequeue
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
            return

        temp = self.front
        print("Deleted:", temp.data)

        self.front = self.front.next

        if self.front is None:
            self.rear = None

    # Display
    def display(self):
        if self.front is None:
            print("Queue is empty")
            return

        temp = self.front

        while temp:
            print(temp.data, end=" ")
            temp = temp.next

        print()

    # 4. Reverse Queue using Stack
    def reverse(self):
        s = []

        while self.front:
            s.append(self.front.data)
            self.front = self.front.next

        self.rear = None

        while s:
            self.enqueue(s.pop())

        print("Queue reversed")

    # 5. Merge Two Queues
    def merge(self, q2):
        temp = q2.front

        while temp:
            self.enqueue(temp.data)
            temp = temp.next

        print("Queues merged")

    # 6. Check Identical Queues
    def identical(self, q2):
        temp1 = self.front
        temp2 = q2.front

        while temp1 and temp2:
            if temp1.data != temp2.data:
                return False

            temp1 = temp1.next
            temp2 = temp2.next

        return temp1 is None and temp2 is None


# Main Program
q1 = Queue()
q2 = Queue()

# Queue 1
q1.enqueue(50)
q1.enqueue(70)
q1.enqueue(80)

# Queue 2
q2.enqueue(10)
q2.enqueue(20)
q2.enqueue(30)

print("Original Queue 1:")
q1.display()

print("Original Queue 2:")
q2.display()

# 4. Reverse Queue
q1.reverse()

print("Reversed Queue:")
q1.display()

# 5. Merge Two Queues
q1.merge(q2)

print("Merged Queue:")
q1.display()

# 6. Check Identical
print("Are queues identical?")
print(q1.identical(q2))