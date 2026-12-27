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

    def insert_begging(self,data):
        new_node=Node(data)

        new_node.next=self.head
        self.head=new_node

    def insert_at_pos(self,data,pos):
        new_node=Node(data)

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
                return
            temp=temp.next
        if temp is None:
            print("invalid position")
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
                print(f"{key} found at position {pos}")
                return
            temp=temp.next
            pos+=1
        print(f"{key} not found")

    def delete_beg(self):
        if self.head is None:
            print("list is empty:")

        self.head=self.head.next

    def delete_end(self):
        if self.head is None:
            return ("list is empty")
        if self.head.next is None:
            self.head=None
        temp=self.head
        while temp.next.next:
            temp=temp.next
        temp.next=None

    def delete_num(self,key):
        if self.head is None:
            return ("list is empty")

        if self.head.data==key:
            self.head=self.head.next

        temp=self.head

        while temp.next and temp.next.data!=key:
            temp=temp.next

        if temp.next is None:
            print('invalid number')
            return

        temp.next=temp.next.next
        





l1=sll()
list=[]
while True:
    print("---menu---")
    print("1:append")
    print("2:display")
    print("3:Insert at beggining")
    print("5:insert at position")

    print("6:search")

    print("7:delete from beg")
    print("8:delete from end")
    print("9:delete number")

    print("4:exit")

    choice=int(input("enter your choice:"))

    if choice==1:
        n=int(input("enter the number of elements:"))
        for i in range(n):
            element=int(input("enter the elements:"))
            list.append(element)
        for element in list:
            l1.append(element)
    elif choice==2:
        l1.display()

    elif choice==3:
        b=int(input("enter number to insert:"))
        l1.insert_begging(b)

    elif choice==5:
        data=int(input("enter a number to insert:"))
        pos=int(input("enter the position:"))

        l1.insert_at_pos(data,pos)

    elif choice==4:
        print("exiting program")
        break

    elif choice==6:
        key=int(input("enter a number to search:"))
        l1.search(key)
    elif choice==7:
        l1.delete_beg()
    elif choice==9:
        key=int(input("enter a number to delte:"))
        l1.delete_num(key)

    elif choice==8:
        l1.delete_end()    
    else:
        print("invalid choice")