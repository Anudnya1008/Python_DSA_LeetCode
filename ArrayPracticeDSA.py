# #Traversal an array 
# arr = [2,4,3,5,6,8,1]
# print("Traversal on an array")
# for i in range(len(arr)):
#     print(arr[i])
# print("Traversal on an array using item directly")

# for item in arr:
#     print(item)
# #Search in an array

# for i in range(len(arr)):
#     if arr[i] == 5:
#         print("Element 5 found at:", i) 
# #insert in an array
# arr.append(9)
# print("new array")
# for item in arr:
#     print(item)

# #deletetion from array
# print("delete from an array by index")
# del arr[2]
# for item in arr:
#     print(item)
# print("delete from an array using remove to remove element ")

# arr.remove(8)

# for item in arr:
#     print(item)



#Linear Seaarch

print("5. Binary Seaarch")

def BinarySearch(arr, target):
    low, high = 0, len(arr)-1
    while low <= high:
        mid = (low+high)//2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid +1
        else:
            high = mid-1
    return -1
    
 
arr1 = [3,6,8,9,12,34,56]
print("Element found at:", BinarySearch(arr1, 34))

print("6. Largest Number")

def LargestNumInarray(arr):
    max_num = arr[0]
    for item in arr:
        if item > max_num:
            max_num = item
    return max_num
arr2 = [3,6, 87, 35,8,9,12,34,56]

print("Largest number in array is :",LargestNumInarray(arr2))

print("7. Reversed array 1st way ")
rev_array = arr1[::-1]
print(rev_array)
arr3 = [1,2,3]
print("7. Reversed array 2nd way ")
for item in reversed(arr3):
    print(item)

print("7. Reversed array 3rd way ")
arr3.reverse()
print("reversed array",arr3)

print("8.Sorted or Not")

def CheckSorted(arr):
    num = arr[0]
    flag = True
    for i in range(len(arr)):
        if arr[i] < num:
            flag = False
            break
        else:
            num = arr[i]
    return flag
print("Is the array sorted", CheckSorted(arr1))

print("11. remove duplicate")

dup_arr = [2,3,4,5,2,4,1,7]

def RemoveDuplicate(arr):
    seen = set()
    unique_arr = []
    for item in arr:
        if item not in seen:
            seen.add(item)
            unique_arr.append(item)
    return unique_arr

print("unique values arr:", RemoveDuplicate(dup_arr))

print("12. zeros to end of array")

zero_arr = [0,2,4,1,0,0,3,0]

zero_arr.sort()
for item in reversed(zero_arr):
    print(item)

print("13. Missing Number in array")

def MissingNum(nums):
    num = len(nums)+1
    totalSum = (num*(num+1))//2
    print(totalSum - sum(nums))

MissingNum([1,2,3,5])

print("14. Missing Number in consecutive array numbers")
missing_arr = [12,13,14,16,17]
min_value= missing_arr[0]
max_value = missing_arr[len(missing_arr)-1]
expected_sum = (max_value *(max_value+1)//2) - (min_value *(min_value-1)//2)
print(expected_sum- sum(missing_arr))

print("14. Rotate Right an array")

def RightRotate(missing_arr, k):
    k = k %len(missing_arr)
    missing_arr = missing_arr[::-1]
    num1 = missing_arr[:k][::-1]
    num2 = missing_arr[k:][::-1]
    print(num1+num2)

RightRotate(missing_arr, 3)

            

