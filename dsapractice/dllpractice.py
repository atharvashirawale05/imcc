class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
class dll:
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
    def display(self):
        temp=self.head
        while temp:
            print(temp.data,end="<->")
            temp=temp.next
        print(None)
    def reverse(self):
        temp=self.head
        while temp.next:
            temp=temp.next
        while temp:
            print(temp.data,end="<->")
            temp=temp.prev
        print(None)
    def insert(self,data,pos):
        new_node=Node(data)
        if pos < 1:
            print("invalid position")
            return
        if pos  == 1:
            new_node.next=self.head
            if self.head:
                self.head.prev=new_node
            self.head=new_node
        temp=self.head
        for i in range (pos - 2):
            if temp is None:
                print("invalid")
                return
            temp=temp.next
        if temp is None:
            print("invalid")
            return
        new_node.next=temp.next
        new_node.prev=temp
        if temp.next:
            temp.next.prev=new_node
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
        print("number is not in list")
    def delete(self,key):
        if self.head is None:
            print("list is empty")
            return
        if self.head.data == key:
            self.head=self.head.next
            if self.head:
                self.head.prev=None
                return
        temp=self.head
        while temp and temp.data != key:
            temp=temp.next
        if temp is None:
            print("invalid")
        if temp.next:
            temp.next.prev=temp.prev
        temp.prev.next=temp.next

s1=dll()
values=[10,30,50,90,38]
for value in values:
    s1.append(value)
s1.display()
s1.reverse()
s1.insert(60,3)
s1.display()
s1.search(60)
s1.search(14)
s1.delete(50)
s1.display()