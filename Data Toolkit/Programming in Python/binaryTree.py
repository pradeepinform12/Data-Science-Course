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
