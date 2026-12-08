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
    def insert_end(self,data):
        new_node=Node(data)    
        if self.head is None:
            self.head=new_node
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=new_node
    def insert_position(self,data,pos):
        new_node=Node(data)
        if pos == 1:
            new_node.next=self.head
            self.head=new_node
            return
        temp=self.head
        for i in range(pos-2):
            if temp is None:
                print("invalid position")
                return
            temp=temp.next
        if temp is None:
            print("invalid position" )
            return
        new_node.next=temp.next
        temp.next=new_node
    def delete_start(self):
        if self.head is None:
            print("list is empty")
            return
        self.head = self.head.next
    def delete_end(self):
        if self.head is None:
            print("list is empty")
            return
        if self.head.next is None:
            self.head=None
            return
        temp = self.head
        while temp.next.next:
            temp = temp.next
        temp.next=None
    def delete_search(self,value):
        if self.head is None:
            print("list is empty")
            return
        if self.head.data == value:
            self.head=self.head.next
            return
        
        temp=self.head
        while temp.next and temp.next.data != value:
            temp=temp.next
            
        if temp.next is None:
            print("invalid")
            return
        temp.next=temp.next.next
    def search(self,key):
        temp=self.head
        while temp:
            if temp.data==key:
                print("element found")
                return
            temp=temp.next
        print("element not found")

ll=LinkedList()
ll.head=Node(10)
second=Node(20)
third=Node(30)
ll.head.next=second
second.next=third

ll.insert_beg(5)

ll.insert_end(40)

ll.insert_position(70,2)

ll.delete_start()
ll.delete_end()

ll.delete_search(5)
ll.search(70)
ll.display()