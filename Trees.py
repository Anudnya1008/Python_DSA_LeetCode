from collections import deque


class TreeNode:
    def __init__(self, val = 0, left = None, right = None):
        self.val = val
        self.right = right
        self.left = left
    
def buildTree(arr):
    if not arr or not arr[0]:
        return None
    
    root = TreeNode(arr[0])
    q = deque([root])
    i = 1
    while q and i < len(arr):
        node = q.popleft()
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            q.append(node.left)
        i +=1
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            q.append(node.right)
        i+=1
    return root

def inOrder(root):
    result = []
    def inOrderTraverse(node):
        if not node:
            return
        
        inOrderTraverse(node.left)
        result.append(node.val)
        inOrderTraverse(node.right)

    inOrderTraverse(root)
    return result

def preOrder(root):
    result = []
    def Traverse(node):
        if not node:
            return
        result.append(node.val)
        Traverse(node.left)
        Traverse(node.right)

    Traverse(root)
    return result

def postOrder(root):
    result = []
    def Traverse(node):
        if not node:
            return
        
        Traverse(node.left)
        Traverse(node.right)
        result.append(node.val)

    Traverse(root)
    return result
arr = [1,2,3,4,5,None,8,None,None,6,7,9]
print(arr)
root = buildTree(arr)
print("Inorder for this tree:", inOrder(root))
print("PreOrder for this tree:", preOrder(root))
print("PostOrder for this tree:", postOrder(root))


def InOrderUsingStack(root):
    if not root:
        return []
    
    result = []
    stack = []
    current = root
    while stack or current:
        while current:
            stack.append(current)
            current = current.left

        current = stack.pop()
        result.append(current.val)
        current= current.right
    return result

def PreOrderUsingStack(root):
    if not root:
        return []
    result = []
    stack = [root]
    while stack:
        node = stack.pop()
        result.append(node.val)

        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return result

def PostOrderUsingStack(root):
    if not root:
        return []
    result = []
    s1 = [root]
    s2 = []
    while s1:
        node = s1.pop()
        s2.append(node.val)

        
        if node.left:
            s1.append(node.left)
        if node.right:
            s1.append(node.right)
    while s2:
        result.append(s2.pop())
    return result
print("All the orders using stack")
print("Inorder for this tree:", InOrderUsingStack(root))
print("PreOrder for this tree:", PreOrderUsingStack(root))
print("PostOrder for this tree:", PostOrderUsingStack(root))


def orderLevelTraversal(root):
    if not root:
        return []
    q = deque([root])
    result = []
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)

            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        result.append(level)
    return result

arr1 = [3,9,20,None,None,15,7]
print("OrderLevel-------------------")
print(arr1)
root1= buildTree(arr1)
print("Order level", orderLevelTraversal(root1))

def MaxDepth(root):
    if not root:
        return 0
    
    left = MaxDepth(root.left)
    right = MaxDepth(root.right)

    return 1+max(left, right)
        
print("Max Depth of Tree", MaxDepth(root1))

def DiameterOfTree(root):
    diameter = 0
    def maxDepth(node):
        nonlocal diameter
        if not node:
            return 0
        left = maxDepth(node.left)
        right = maxDepth(node.right)
        diameter = max(diameter, left+right)
        return 1+max(left, right)
    maxDepth(root)
    return diameter

root3 = buildTree([1,2,3,4,5])
print("Diameter of tree", DiameterOfTree(root3))

def IdentialOrNot(p, q):
    if not p or not q:
        return p == q
    return p.val == q.val and IdentialOrNot(p.left, q.left) and IdentialOrNot(p.right, q.right)

p= buildTree([1,2,3])
q = buildTree([1,2,3])
print("Both the binary trees are :", IdentialOrNot(p,q))
    
def ZigZag(root):
    if not root:
        return []
    result = []
    q = deque([root])
    left_to_right = True
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)

            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

        if not left_to_right:
            level.reverse()
        result.append(level)
        left_to_right = not left_to_right
    return result

print("ZigZag Traversal on BT", ZigZag(root1))

def maxSum(root):
    total = float('-inf')
    def totalVal(node):
        nonlocal total
        if not node:
            return 0
        
        left = max(totalVal(node.left),0)
        right = max(totalVal(node.right), 0)
        curr_sum = node.val + left+right
        total = max(total, curr_sum)
        return node.val + max(left, right)
    totalVal(root)
    return total

print("max path sum in tree:", maxSum(p))

def isSymmetric(root):
    if not root:
        return True
    q = deque([(root.left, root.right)])
    while q:
        t1, t2 = q.popleft()
        if t1 is None and t2 is None:
            continue

        if t1 is None or t2 is None or t1.val != t2.val:
            return False
        
        q.append((t1.left, t2.right))
        q.append((t1.right, t2.left))
    return True

root4= buildTree([1,2,2,3,4,4,3])
print("The BT is symetric or not", isSymmetric(root4))


def BoundaryTree(root):
    if not root:
        return []
    result = []
    def leafNode(node):
        if node.left is None and node.right is None:
            return True
        return False
    def addLeft(node):
        while node:
            if not leafNode(node):
                result.append(node.val)

            node = node.left if node.left else node.right

    def addRight(node):
        stack = []
        while node:
            if not leafNode(node):
                if not leafNode(node):
                    stack.append(node.val)

            node = node.right if node.right else node.left
        while stack:
            result.append(stack.pop())
        


    def addLeaves(node):
        if not node:
            return
        if leafNode(node):
            result.append(node.val)
        addLeaves(node.left)
        addLeaves(node.right)
    if not leafNode(root):
        result.append(root.val)

    addLeft(root.left)
    addLeaves(root)
    addRight(root.right)
    return result


root5 = buildTree([1,2,3,4,5,6,None,None,None,7,8,9,10])
print("boundary of tree:",BoundaryTree(root5))
    
    
