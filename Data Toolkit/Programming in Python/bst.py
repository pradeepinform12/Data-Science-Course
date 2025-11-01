# Insert function in BST
# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
# Binary Tree traversal (Inorder)
def inorder(root):
    if root:
        inorder(root.left)       # Left subtree
        print(root.data, end=" ") # Node
        inorder(root.right)      # Right subtree
# Tree banate hain
root = Node(10)
root.left = Node(5)
root.right = Node(20)
root.left.left = Node(3)
root.left.right = Node(7)
print("Inorder Traversal of Binary Tree:")
inorder(root)
def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.data:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root
# Inorder Traversal (sorted order)
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)
root = None
values = [50, 30, 20, 40, 70, 60, 80]
for v in values:
    root = insert(root, v)
print("Inorder Traversal of BST:")
inorder(root)
