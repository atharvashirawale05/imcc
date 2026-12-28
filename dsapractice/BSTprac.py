class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

class BST:
    def __init__(self):
        self.root=None

    def insert(self,current,data):
        if current is None:
            return Node(data)

        if data<current.data:
            current.left=self.insert(current.left,data)

        elif data>current.data:
            current.right=self.insert(current.right,data)

        return current

    def inorder(self,current):
        if current:
            self.inorder(current.left)
            print(current.data,end=" ")
            self.inorder(current.right)

    def preorder(self,current):
        if current:
            print(current.data,end=" ")
            self.preorder(current.left)
            self.preorder(current.right)

    def postorder(self,current):
        if current:
            self.postorder(current.left)
            self.postorder(current.right)
            print(current.data,end="  ")


tree=BST()

tree.root=tree.insert(tree.root,50)
tree.root=tree.insert(tree.root,30)
tree.root=tree.insert(tree.root,70)
tree.root=tree.insert(tree.root,20)
tree.root=tree.insert(tree.root,40)
tree.root=tree.insert(tree.root,60)
tree.root=tree.insert(tree.root,80)
tree.root=tree.insert(tree.root,10)

print("Inorder")
tree.inorder(tree.root)

print("\nPreorder")
tree.preorder(tree.root)

print("\nPostorder:")
tree.postorder(tree.root) 