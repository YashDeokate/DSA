class Node:
    def __init__(self, val):
        self.data = val
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, val):
        nn = Node(val)
        if self.front == None:
            self.front = nn
            self.rear = nn
        else:
            self.rear.next = nn
            self.rear = nn

    def see(self):
        temp = self.front
        while temp:
            print(temp.data, end=" ")
            temp = temp.next

    def dequeue(self):
        temp = self.front
        print("deleted node", temp.data)
        self.front = self.front.next
        temp.next = None

    def merge(self, q):
        self.rear.next = q.front

    def identical(self, q2):
        temp1 = self.front
        temp2 = q2.front

        while temp1 and temp2:
            if temp1.data != temp2.data:
                return False
            temp1 = temp1.next
            temp2 = temp2.next

        if temp1 is None and temp2 is None:
            return True
        else:
            return False


q = Queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.enqueue(4)
q.enqueue(5)
q.see()

print("after dequeue")
q.dequeue()
q.see()

q2 = Queue()
q2.enqueue(6)
q2.enqueue(7)
q2.enqueue(8)
q.merge(q2)

print("\nmerging queue")
q.see()

q3 = Queue()
q3.enqueue(6)
q3.enqueue(7)
q3.enqueue(8)

print("check if queues are identical")
a = q2.identical(q3)
print(a)