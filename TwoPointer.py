print("Two pointer with sorted array")
def FindTargetWithTwoSum(arr, target):
    left, right = 0, len(arr)-1
    while left <= right:
        sum = arr[left] + arr[right]
        if sum == target:
            return arr[left], arr[right]
        elif sum > target:
            right-=1
        else:
            
            left+=1

print(FindTargetWithTwoSum([1,2,3,4,5,6,7,8,9],7))

print("3 sum as zero")

    
#Brute force 3 sum
def ThreeSumProblem(arr):
    x_set = set()
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
             for k in range(j+1, len(arr)):
                 if arr[i] +arr[j] +arr[k] == 0:

                    triplet = tuple(sorted([arr[i], arr[j], arr[k]]))   
                    if triplet not in x_set:
                         
                        x_set.add(tuple([arr[i], arr[j] , arr[k]]))
    return x_set

print(ThreeSumProblem([-1, 0, 1, 2, -1, -4]))

#optimized three sum

def ThreeSumOptimized(arr):
    arr.sort()
    x_set = set()
    for i in range(len(arr)):
        j = i+1
        k = len(arr)-1
        if i >0 and arr[i] == arr[i-1]:
            continue
        while j< k:
            sum = arr[i] +arr[j] +arr[k]
            
            if sum == 0:
                triplet = tuple([arr[i] , arr[j], arr[k]])
                x_set.add(triplet)
                k-=1
                j+=1
                while j<k and arr[j] == arr[j-1]:
                    j+=1
                while j < k and arr[k] == arr[k + 1]:
                    k -= 1
            elif sum< 0 :
                j+=1
            else:
                k-=1
    return x_set


print(ThreeSumOptimized([-1, 0, 1, 2, -1, -4]))


                     


        
