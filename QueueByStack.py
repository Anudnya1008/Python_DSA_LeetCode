class MyQueue:
    def __init__(self):
        self.inStack = []
        self.outStack = []

    def push(self, x:int) -> None:
        self.inStack.append(x)
    
    def trasfer_data_to_outStack(self):
        if not self.outStack:
            while self.inStack:
                self.outStack.append(self.inStack.pop())
    
    def peek(self):
        self.trasfer_data_to_outStack()
        return self.outStack[-1]
    def pop(self):
        self.trasfer_data_to_outStack()
        return self.outStack.pop()
    
    def empty(self):
        return not self.inStack and not self.outStack
    



q = MyQueue()
q.push(10)
q.push(20)
q.push(30)

print(q.peek())   # Output: 10
print(q.pop())    # Output: 10
print(q.empty())  # Output: False
 