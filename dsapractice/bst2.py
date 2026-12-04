class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # 1. Insert
    def insert(self, root, data):
        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data) 

        elif data > root.data:
            root.right = self.insert(root.right, data)

        return root

    # 2. Inorder (Left, Root, Right)
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # 3. Preorder (Root, Left, Right)
    def preorder(self, root):
        if root:
            print(root.data, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    # 4. Postorder (Left, Right, Root)
    def postorder(self, root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data, end=" ")

    # 5. Find Minimum
    def findmin(self, root):
        if root is None:
            return None

        while root.left:
            root = root.left

        return root.data

    # 6. Find Maximum
    def findmax(self, root):
        if root is None:
            return None

        while root.right:
            root = root.right

        return root.data

    # 7. Count Nodes
    def count(self, root):
        if root is None:
            return 0

        return 1 + self.count(root.left) + self.count(root.right)

    # 8. Search
    def search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True

        if key < root.data:
            return self.search(root.left, key)

        return self.search(root.right, key)


# Main program
tree = BST()

tree.root = tree.insert(tree.root, 50)
tree.root = tree.insert(tree.root, 30)
tree.root = tree.insert(tree.root, 70)
tree.root = tree.insert(tree.root, 20)
tree.root = tree.insert(tree.root, 40)
tree.root = tree.insert(tree.root, 60)
tree.root = tree.insert(tree.root, 80)

print("Inorder:")
tree.inorder(tree.root)

print("\nPreorder:")
tree.preorder(tree.root)

print("\nPostorder:")
tree.postorder(tree.root)

print("\nMinimum:", tree.findmin(tree.root))

print("Maximum:", tree.findmax(tree.root))

print("Total Nodes:", tree.count(tree.root))

print("Search 40:", tree.search(tree.root, 40))