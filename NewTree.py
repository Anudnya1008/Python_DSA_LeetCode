from collections import deque

class TreeNode:
    def __init__(self, val =0, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right
        
def buildTree(arr):
    if not arr or not arr[0]:
        return None
    root = TreeNode(arr[0])
    q = deque([root])
    i = 1
    while q and i< len(arr):
        node = q.popleft()
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            q.append(node.left)
            i+=1
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            q.append(node.right)
            i+=1
    return root
    
arr = [1,2,3,None,4,5,6,7]
root = buildTree(arr)
print(arr)

def inorderTree(root):
    result = []