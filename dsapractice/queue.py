class queue:
    def __init__(self):
        self.queue=[]
    def enqueue(self,data):
        self.queue.append(data)
        print("added")
    def dequeue(self):
        if len(self.queue)==0:
            print("queue underflow")
        else:
            print("deleted",self.queue.pop(0))
    def peek(self):
        if len(self.queue)==0:
            print("queue empty")
        else:
            print("first element:",self.queue[0])
    def display(self):
        if len(self.queue)==0:
            print("queue empty")
        else:
            print("queue:",self.queue)

obj=queue()
obj.enqueue(89)
obj.enqueue(20)
obj.enqueue(98)
obj.enqueue(56)
obj.enqueue(45)
obj.dequeue()
obj.display()
obj.peek()
