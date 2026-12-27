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

    def insert_beg(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            return
        new_node.next=self.head
        self.head.prev=new_node
        self.head=new_node

    def insert(self,data,pos):
        new_node=Node(data)
        if pos<1:
            return("invalid")
        if pos==1:
            self.insert_beg(data)
            return
        temp=self.head
        for i in range (pos-2):
            if temp is None:
                return("invalid")
            temp=temp.next
        if temp is None:
            return("invalid")
        new_node.next=temp.next
        new_node.prev=temp
        if temp.next:
            temp.next.prev=new_node
        temp.next=new_node 

    def delete(self,key):
        if self.head is None:
            return("list is empty")
        if self.head.data==key:
            self.head=self.head.next
            if self.head:
                self.head.pre=None
                return
        temp=self.head
        while temp.next and temp.next.data != key:
            temp=temp.next
        if temp is None:
            return("invalid")
        if temp.next:
            temp.next.prev=temp.prev
        temp.prev.next=temp.next
    def search(self,key):
        if self.head is None:
            return("empty")
        temp=self.head
        while temp:
            if temp.data==key:
                print("found")
                return
            temp=temp.next
        print("not found")
    

l1=dll()
list=[10,20,30,40,50]
for value in list:
    l1.append(value)
l1.display()
l1.reverse()
l1.insert_beg(34)
l1.display()
l1.insert(4,4)
l1.display()
l1.delete(34)
l1.display()
l1.search(4)