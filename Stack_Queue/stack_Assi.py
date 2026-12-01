# Q. 1 Create a Stack with following operations
# 1. Push  
# 2. Pop  
# 3. Display 
# 4. Reverse String using Stack  
# 5. Reverse Stack using another Stack   

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def isEmpty(self):
        if self.top == None:
            return True
        else:
            return False

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.isEmpty():
            print("Stack Underflow! Stack empty!")
        else:
            print("Popped Item: ", self.top.data)
            self.top = self.top.next

    def display(self):
        if self.isEmpty():
            print("Stack Empty!")
        else:
            temp = self.top
            print("Stack Top to Bottom:")
            while temp != None:
                print(temp.data)
                temp = temp.next

    def reverse_string(self, text):
        s2 = Stack()
        for ch in text:
            s2.push(ch)

        result = ""
        while s2.top != None:
            result = result + s2.top.data
            s2.top = s2.top.next

        print("Reversed String:", result)

    def reverse_stack(self):
        if self.isEmpty():
            print("Stack Underflow! Stack empty!")
        else:
            s2 = Stack()
            while self.top != None:
                temp = self.top.data
                self.top = self.top.next
                s2.push(temp)

            self.top = s2.top
            print("Stack Reversed:")


ob1 = Stack()
ob1.push(10)
ob1.push(20)

for x in [30, 40, 50, 60]:
    ob1.push(x)

ob1.display()
ob1.pop()
ob1.display()
ob1.reverse_string("HELLO")
ob1.reverse_stack()
ob1.display()