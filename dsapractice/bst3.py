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
            print(root.data,end=" ")
    def min(self,root):
        if root is None:
            return None
        while root.left:
            root=root.left
        return root.data
    def max(self, root):
        if root is None:
            return None
        while root.right:
            root=root.right
        return root.data
    def count(self,root):
        if root is None:
            return 0
        return 1 + self.count(root.left) + self.count(root.right)
    def search(self,root,key):
        if root is None:
            return False
        if root.data == key :
            return True
        if key < root.data:
            return self.search(root.left,key)
        return self.search(root.right,key)
    def delete(self,root,key):
        if root is None:
            return None
        elif key<root.data:
            root.left=self.delete(root.left,key)
        elif key>root.data:
            root.right=self.delete(root.right,key)
        else:
            if root.left is None and root.right is None:
                return None
            elif root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            temp=root.right
            while temp.left:
                temp=temp.left
            root.data=temp.data
            root.right=self.delete(root.right,temp.data)
        return root
tree=BST()
tree.root=tree.insert(tree.root,10)
tree.root=tree.insert(tree.root,25)
tree.root=tree.insert(tree.root,40)
tree.root=tree.insert(tree.root,60)
tree.root=tree.insert(tree.root,70)
tree.root=tree.insert(tree.root,90)
print("Inorder")
tree.inorder(tree.root)

print("\npreorder")
tree.preorder(tree.root)

print("\npostorder")
tree.postorder(tree.root)

print("\n min",tree.min(tree.root))
print("\n max",tree.max(tree.root))
print("\n node count",tree.count(tree.root))
print("\n find 40:",tree.search(tree.root,40))
tree.root=tree.delete(tree.root,40)
print("after delete")
tree.inorder(tree.root )