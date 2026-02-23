class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]: # check whether minstack is empty so add or if value is less than min stack so add
            self.min_stack.append(val)

    def pop(self):
        if not self.stack:
            return None
        val = self.stack.pop()
        if val == self.min_stack.pop(): #need to pop from min_stack what we popped from stack 
            return val

    def top(self):
        return self.stack[-1]
    
    def getMin(self):
        return self.min_stack[-1]


min_stack = MinStack()
min_stack.push(5)
min_stack.push(2)
min_stack.push(2)
min_stack.push(1)

print(min_stack.getMin())  # 1
min_stack.pop()
print(min_stack.getMin())  # 2
min_stack.pop()
print(min_stack.getMin())  # 2
min_stack.pop()
print(min_stack.getMin())  # 5




    