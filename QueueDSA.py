from collections import deque
#creation
queue = deque()

#insertion at the end
queue.append(10)
queue.append(20)

queue.append(30)

#travsersal
for item in queue:
    print(item)

#deletion from front
print("delete from queue:",queue.popleft())

#search
def searchInqueue(que, target):
    return target in que

print(searchInqueue(queue, 20))

#update in a queue
def update(que, old_val, new_val):
    for i in range(len(que)):
        if que[i] == old_val:
            que[i] = new_val
    return que

queval = update(queue, 20, 50)
for item in queval:
    print(item)





