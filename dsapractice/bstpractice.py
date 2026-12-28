class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
class bst:
    def __init__(self):
        self.root=None

    def insert(self,current,data):
        if current is None:
            return node(data)

        if data<current.data:
            current.left=self.insert(current.left,data)

        elif data>current.data:
            current.right=self.insert(current.right,data)

        return current

    def inorder(self,current):
        if current:
            self.inorder(current.left)
            print(current.data,end="")
            self.inorder(current.right)

    def preorder(self,current):
        if current:
            print(current.data,end="")
            self.preoder(current.left)
            self.preoder(current.right)

    def postorder(self,current):
        if current:
            self.postorder(current.left)
            self.postorder(current.right)
            print(current.data,end="")

tree=bst()
list=[40,50,60,30,20]
for value in list:
    tree.root=tree.insert(tree.root,list)
print("inorder:")

tree.inorder(tree.root)

print("\npostorder:")
tree.postorder(tree.root)