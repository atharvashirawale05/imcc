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
        if self.head is None:
            print("list is empty")
            return
        temp=self.head
        while True:
            print(temp.data,end="->")
            temp=temp.next
            if temp == self.head:
                break
        print("(head)")
    def insert(self,data,pos):
        new_node=Node(data)
        if pos < 1:
            print("invalid position")
            return
        if pos == 1:
            if self.head is None:
                self.head=new_node
                new_node.next=self.head
                return
            temp=self.head
            while temp.next != self.head:
                temp=temp.next
            new_node.next=self.head
            temp.next=new_node
            self.head=new_node
            return
        temp=self.head
        count=1
        if self.head is None:
            print("empty")
            return
        while count < pos - 1 and temp.next != self.head:
            temp=temp.next
            count+=1
        if count != pos - 1:
            print("invalid")
            return
        new_node.next=temp.next
        temp.next=new_node
    def search(self,key):
        if self.head is None:
            print("list is empty ")
            return
        pos = 1
        temp=self.head
        while True:
            if temp.data == key:
                print(f"{key} is at position {pos}")
                return
            temp=temp.next
            pos += 1

            if temp.next == self.head:
                break
        print("not found")
    def delete(self,key):
        if self.head is None:
            print("list is empty")
        if self.head.data==key:
            if self.head.next==self.head:
                self.head=None
                return
            temp=self.head
            while temp.next != self.head:
                temp=temp.next
            self.head=self.head.next
            temp.next=self.head
            return
        temp=self.head
        while temp.next!=self.head and temp.next.data != key:
            temp=temp.next
        if temp.next==self.head:
            print("value not found")
            return
        temp.next=temp.next.next


s1=scll()
values=[10,324,5,54,76]
for value in values:
    s1.append(value)
s1.display()
s1.insert(5,4)
s1.display()
s1.search(1)
s1.search(5)
s1.delete(324)
s1.delete(10)
s1.delete(76)
s1.display()
