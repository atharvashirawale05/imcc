class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
class BST:
    def __init__(self):
        self.root=None
    def insert(self,root,data):
        if root is None:
            return Node(data)
        if data<root.data:
            root.left=self.insert(root.left,data)
        elif data>root.data:
            root.right=self.insert(root.right,data)
        return root
    def inorder(self,root):
        if root:
            self.inorder(root.left)
            print(root.data,end=" ")
            self.inorder(root.right)
    def preorder(self,root):
        if root:
            print(root.data,end=" ")
            self.preorder(root.left)
            self.preorder(root.right)
    def postorder(self,root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data,end="  ")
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
print("\n preorder")
tree.preorder(tree.root)
print("\n postorder:")
tree.postorder(tree.root)
