from collections import deque


class MyStack:
    def __init__(self):
        self.q = deque()

    def push(self, x:int) ->None:
        self.q.append(x)
        for _ in range(len(self.q)-1):
            self.q.append(self.q.popleft())

    def pop(self):
        return self.q.popleft()
    
    def top(self):
        return self.q[0]
    
    def empty(self) ->bool:
        return not self.q
    
s = MyStack()
s.push(10)
s.push(20)
s.push(30)
print(s.top())  # ➜ 30
print(s.pop())  # ➜ 30
print(s.top())  # ➜ 20

print("____________Circular Queue__________")
class CircularQueue:
    def __init__(self, k :int):
        self.q = [0] *k
        self.head = -1
        self.tail = -1
        self.size = k

    def enQueue(self, x:int) ->None:
        if self.IsFull():
            return False
        if self.isEmpty():
            self.head = 0
        self.tail = (self.tail+1) % self.size
        self.q[self.tail] = x
        return True

    def deQueue(self):
        if self.isEmpty():
            return False
        if self.head == self.tail:
            self.head =-1
            self.tail =-1
            return True
        self.head = (self.head+1) % self.size
        return True
    
    def Front(self):
        if self.isEmpty():
            return -1
        return self.q[self.head]
    
    def Rear(self):
        if self.isEmpty():
            return -1
        return self.q[self.tail]
    
    def isEmpty(self):
        return self.head == -1
    
    def IsFull(self) ->bool:
        return (self.tail +1) % self.size == self.head
        
cq = CircularQueue(3)

print(cq.enQueue(1))  # True
print(cq.enQueue(2))  # True
print(cq.enQueue(3))  # True
print(cq.enQueue(4))  # False, queue is full

print(cq.Rear())      # 3
print(cq.IsFull())    # True

print(cq.deQueue())   # True
print(cq.enQueue(4))  # True

print(cq.Rear())      # 4
