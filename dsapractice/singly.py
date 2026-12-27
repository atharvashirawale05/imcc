class node:
    def __init__(self,data):
        self.data=data
        self.next=None
class sll:
    def __init__(self):
        self.head=None

    def append(self,data):
        new_node=node(data)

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
        new_node=node(data)

        if pos<1:
            print("invalid position")
            return
        if pos==1:
            new_node.next=self.head
            self.head=new_node
            return
        temp=self.head
        for i in range (pos - 2):
            if temp is None:
                print("invalid position")
            temp=temp.next
        if temp is None:
            print("invalid position")
        new_node.next=temp.next
        temp.next=new_node

    def search(self,key):
        pos=1
        if self.head is None:
            print("list is empty")
        temp=self.head
        while temp:
            if temp.data==key:
                print(f"{key} found at {pos}")
                return
            temp=temp.next
            pos+=1
        print(f"{key} not found")
    def delete(self,key):
        if self.head is None:
            print("list is empty:")
            return
        if self.head == key:
            self.head.next=self.head
            return
        temp=self.head
        while temp.next and temp.next.data != key:
            temp=temp.next
        if temp.next is None:
            print("invalid")
            return
        temp.next=temp.next.next
l1=sll()
n=int(input("enter number of elemnets:"))
list=[]
for i  in range (n):
    element=int(input("enter the elements:"))
    list.append(element)
for element in list:
    l1.append(element)
l1.display()
l1.insert(9,5)
l1.display()
l1.search(5)
l1.delete(9)
l1.display()