class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None
    def display(self):
        temp=self.head

        while temp:
            print(temp.data,end='->')
            temp=temp.next
        print(None)
    def insert_beg(self,data):
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node

ll=LinkedList()
ll.head=Node(10)
second=Node(20)
third=Node(30)
ll.head.next=second
second.next=third
ll.insert_beg(5)
ll.display()