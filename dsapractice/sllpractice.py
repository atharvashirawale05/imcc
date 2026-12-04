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
        if pos<1:
            print("invalid")
            return
        if pos == 1:
            new_node.next=self.head
            self.head=new_node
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
    def search(self,key):
        if self.head is None:
            print("list is empty")
            return
        temp=self.head
        while temp:
            if temp.data == key:
                print("number found")
                return
            temp=temp.next
        print("not found")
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
            print("invalid value")
            return
        temp.next=temp.next.next
s1=sll()
s1.append(10)
s1.append(70)
s1.append(90)
s1.append(40)
s1.append(20)
s1.display()
s1.insert(30,5)
s1.display()
s1.search(40)
s1.delete(40)
s1.display()
s1.delete(20)
s1.display()