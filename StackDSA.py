class Stack:
    def __init__(self):
        self.stack = []
        self.min_stack = []
    
    def push(self, x):
        self.stack.append(x)
        if self.min_stack and x <= self.stack[-1]:
            self.min_stack.append(x)
    
    def pop(self):
        if not self.is_empty():
            return self.values.pop(0)
        else:
            return "Stack is empty"
    def peek(self): #top element
        if not self.is_empty():
            return self.values[-1]
        else:
            return "Stack is empty"
    
    def is_empty(self):
        return len(self.values) ==0
    
    def traversal(self):
        for item in reversed(self.values):
            print(item)

    def search(self, item):
        return item in self.values
    



paran = "({[]})"
def ValidParanthesisvalues(s:str) ->bool:
    stack = []
    closeToOpen = { ")":"(", "]":"[", "}":"{" }
    for c in s:
        if c in closeToOpen: # it will check key matching 
            if stack and stack[-1] == closeToOpen[c]:
                stack.pop()
            else:
                return False
        else:
            stack.append(c)
    return True if not stack else False

print(ValidParanthesisvalues(paran))


print("Evaluate Reverse Polish Notation ")
tokens = ["1","2","+","3","*","4","-"]

def ReverseNotation(tokens):
    stack = []
    for item in tokens:
        if item.isdigit():
            stack.append(int(item))
        else:
            b = stack.pop()
            a = stack.pop()
            if item == '+':
                stack.append(a + b)
            elif item == "*":
                stack.append(a*b)
            elif item == "-":
                stack.append(a-b)
            elif item == "/":
                stack.append(a/b)
    return stack.pop()

print(ReverseNotation(tokens))

print ("Generate Parentheses")

n = 3

                
def finalPrices(prices):
        i = 0
        j = i+1
        for i in range(len(prices)):
            j = j+i
            while j < len(prices):
                if prices[j] <= prices[i]:
                    prices[i] = prices[i] - prices[j]
                    break
                else:
                    j +=1
        return prices

print(finalPrices([8,4,6,2,3]))

def makeGood(s):
        result = []
        i =0
        while i < len(s):
            j = i+1
            if j < len(s):
                if s[i].islower() != s[j].islower():
                    i = i+2
                else:
                    result.append(s[i])
                    i+=1
            else:
                result.append(s[i])
                i+=1
        return ''.join(result)
print(makeGood("leEeetcode"))


#recursion and backtracking

print("Next Greater Element")

def nextGreater(num):
    stack =[]
    result = []
    r = len(num)-1
    for i in range(r, -1,-1):
        while stack and stack[-1] <= num[i]:
            stack.pop()
        if not stack:
            result.append(-1)
        else:
            result.append(stack[-1])
        stack.append(num[i])
        
    return result[::-1]
print(nextGreater([1,3,5,3,2,6]))

def nextGreaterElements(nums):
        stack = []
        n = len(nums)
        result =[0]*n
        for i in range(2*n-1, -1,-1):
            while stack and stack[-1] <=nums[i%n]:
                stack.pop()
            if i < n:
                if not stack:
                    result[i] = -1
                else:
                    result[i] = stack[-1]
            
            stack.append(nums[i%n])
        return result
print(nextGreaterElements([1,2,1]))



def canPlaceFlowers(flowerbed, n):
        l = 0
        stack = []
        while l < len(flowerbed) and n > 0:
            if flowerbed[l] == 1:
                stack.append(flowerbed[l])
            elif flowerbed[l] == 0 and stack[-1] ==1:
                stack.append(1)
            elif flowerbed[l] == 0 and stack[-1] == 0:
                stack.pop()
                stack.append(1)
                n= n-1
            l = l+1
        return True if n==0 else False
print(canPlaceFlowers([1,0,0,0,0,1], 2))

def canJump(nums):
        max_num = 0
        for i in range(len(nums)):
            if nums[i] + i >= max_num:
                max_num = nums[i]+i
        if max_num >= len(nums)-1:
            return True
        else:
            return False
print(canJump([3,2,1,0,4]))

def largestOddNumber(num):
        i = len(num)-1
        while i >= 0:
            if int(num[i])% 2== 0:
                i-=1
                continue
            else:
                return num[:i]
        return ''
print(largestOddNumber('52'))