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
    def display(self):
        temp=self.head
        while temp:
            print(temp.data,end="->")
            temp=temp.next
        print(None)
    def insert(self,data,pos):
        new_node=Node(data)
        if pos < 1:
            print("Invalid position")
            return
        if pos == 1:
            new_node.next=self.head
            self.head=new_node
            return
        temp=self.head
        for i in range(pos - 2):
            if temp is None:
                print("invalid position")
                return
            temp=temp.next
        if temp is None:
            print("invalid")
            return
        new_node.next=temp.next
        temp.next=new_node
    def search(self,key):
        if self.head is None:
            print("list is empty")
            return
        pos=1
        temp=self.head
        while temp:
            if temp.data==key:
                print(f"{key} found at {pos}")
                return 
            temp=temp.next
            pos+=1
        print("not found")
    def delete(self,key):
        if self.head is None:
            print("list is empty")
            return
        if self.head.data == key:
            self.head=self.head.next
            return
        temp=self.head
        while temp.next and temp.next.data != key:
            temp=temp.next
        if temp.next is None:
            print("invalid value")
            return
        temp.next=temp.next.next



l1=sll()
values=[10,30,40,70,90]
for value in values:
    l1.append(value)
l1.display()
l1.insert(50,4)
l1.display()
l1.search(90)
l1.delete(10)
l1.display()