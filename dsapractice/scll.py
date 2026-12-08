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
            if temp==self.head:
                break
        print("back to head")
    def pos(self,data,pos):
        new_node=Node(data)
        if pos<1:
            print("invalid position")
            return
        if pos==1:
            if self.head is None:
                self.head=new_node
                new_node.next=self.head
                
                return
            temp=self.head 
            while temp.next != temp.head:
                temp=temp.next
            new_node=self.head
            temp.next=new_node
            self.head=new_node
            return
        temp=self.head
        for i in range(pos-2):
            if temp.next == self.head:
                print("invalid position")
                return
            temp=temp.next
        new_node.next=temp.next
        temp.next=new_node

ll=scll()
ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)
ll.display()
ll.pos(50,4)
ll.display()