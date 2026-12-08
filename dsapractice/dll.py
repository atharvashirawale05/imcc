class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
class DLL:
    def __init__(self):
        self.head=None
    def append(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=new_node
        new_node.prev=temp
    def print_forward(self):
        temp=self.head
        while temp:
            print(temp.data,end="->")
            temp=temp.next
        print(None)
    def print_reverse(self):
        temp=self.head
        if temp is None:
            print("list is empty")
            return
        while temp.next:
            temp=temp.next
        while temp:
            print(temp.data,end="<->")
            temp=temp.prev
        print(None)
    def insert(self,data,pos):
        new_node=Node(data)
        if pos<1:
            print("incorrect")
            return
        if pos==1:
            new_node.next=self.head
            if self.head:
                self.head.prev=new_node
            self.head=new_node
        temp=self.head
        for i in range(pos-2 ):
            if temp is None:
                print("invalid")
            temp=temp.next
        if temp is None:
            print("invalid")
            return
        new_node.next=temp.next
        new_node.prev=temp
        if temp.next:
            temp.next.prev=new_node
        temp.next=new_node
         
p1=DLL()
p1.append(10)
p1.append(20)
p1.append(30)
p1.append(40)
p1.insert(60,4)
p1.print_forward()
p1.print_reverse()