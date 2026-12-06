class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class scll:
    def __init__(self):
        self.head=None
    def append(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            new_node.next=self.head
            return
        temp=self.head
        while temp.next != self.head:
            temp=temp.next
        temp.next=new_node
        new_node.next=self.head
    def display(self):
        temp=self.head
        while temp:
            print(temp.data,end="->")
            temp=temp.next
            if temp.next==self.head:
                break

        print("(head)")
    def search(self,key):
        if self.head is None:
            print("list is empty")
            return
        pos=1
        temp=self.head
        while temp:
            if temp.data==key:
                print(f"{key} found at position {pos}")
                return
            temp=temp.next
            pos += 1
            if temp.next==self.head:
                break
        print("value not found")
s1=scll()
values=[10,20,456,67,97]
for value in values:
    s1.append(value)
s1.display()        
s1.search(10)
