# Array, Linked List, stack, queue are the linear data structure.
# Tree and Graph are the non linear data structure.

# Tree traversal (PreOrder,InORDER, PostOrder)


class Node :
    def __init__(self,value):
        self.left = None
        self.right = None
        self.value = value

def preOrder (root):
    if(root != None):
        # Tree Traversal are use in Recursion method to traversing the array
        
        print(root.value, end=" ")
        preOrder(root.left)
        preOrder(root.right)

def InOrder (root):
    if(root != None):
        InOrder(root.left)
        print(root.value, end=" ")
        InOrder(root.right)

def PostOrder (root):
    if(root != None):
        PostOrder(root.left)
        PostOrder(root.right)
        print(root.value, end=" ")




root = Node(1)
root.left = Node(3)
root.right = Node(5)

root.left.left = Node(2)
root.left.right = Node(4)
root.right.right = Node(8)
print("PreOredr")
preOrder(root)
print(end=" \n")
print("InOrder")
InOrder(root)

print(end=" \n")
print("PostOrder")
PostOrder(root)