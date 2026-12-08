class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class sll:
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
    def insert(self,data,pos):
        new_node=Node(data)
        if pos < 1:
            print("invalid position")
            return
        if pos == 1:
            new_node.next=self.head
            self.head=new_node
            return
        temp=self.head
        for i in range(pos - 2):
            if temp is None:
                print("invalid")
                return
            temp=temp.next
        if temp is None:
            print("invalid")
            return
        new_node.next=temp.next
        temp.next=new_node
    def display(self):
        temp=self.head
        while temp:
            print(temp.data,end="->")
            temp=temp.next
        print(None)
    def search(self,key):
        temp=self.head
        pos=1
        while temp:
            if temp.data == key:
                print(f"{key} found at position {pos}")
                return
            temp=temp.next
            pos += 1
        print("no number found")
    def delete(self,value):
        if self.head is None:
            print("list is empty")
            return
        if self.head == value:
            self.head=self.head.next
        temp=self.head
        while temp.next and temp.next.data != value:
            temp=temp.next
        if temp.next is None:
            print("invalid")
            return
        temp.next=temp.next.next
l1=sll()
n=int(input("enter number of elements:"))
values=[]
for i in range (n):
    value=int(input("enter the elements:"))
    values.append(value)
for value in values:
    l1.append(value)
l1.display()
d=int(input("enter a number to insert:"))
p=int(input("enter a position:"))


l1.insert(d,p)
k=int(input("enter a number to search:"))
l1.search(k)
l1.display()