class stack:
    def __init__(self):
        self.stack=[]

    def push(self,data):
        self.stack.append(data)
        print("data added")

    def pop(self):
        if len(self.stack)==0:
            print("stack underflow")
        else:
            print("elemen deleted",self.stack.pop())

    def peek(self):
        if len(self.stack)==0:
            print("stack is empty")
        else:
            print("elemt at top",self.stack[-1])
    def display(self):
        if len(self.stack)==0:
            print("stack is empty")
        else:
            print("stack:",self.stack[::-1])

obj=stack()
obj.push(54)
obj.push(45)
obj.push(15)
obj.push(89)
obj.push(65)

obj.pop()
obj.peek()
obj.display()
