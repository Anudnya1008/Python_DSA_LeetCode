from itertools import permutations
from typing import Counter


str2 = "hello, how are you?"
for i in str2:
    print(i)

print("__________________________")


if 'o' in str2:
    print("True")
    

for i in range(len(str2)):
    if str2[i] == 'w':
        print("Fount at:", i)
    
index = 7
word_insert = "Anu "

s = str2[:index] + word_insert + str2[index:]
print(s)


s1 = s[:7] + s[11:] 
print(s1)

new_str2 = s.replace("are ", "")
print(new_str2)


print("Vowels and consonet counts")

vowels = ['a', 'e', 'i', 'o','u']
count = 0
for x in "hello":
    if x in vowels:
        count+=1
    
print("vowels:" , count)
print("Consonents:", (len("hello")-count))

print("Palindrome")
pali = "madam"


if pali == pali[::-1]:
    print("It is palindrome:", pali)
else:
    print("Not a palindrome:", pali)    

print("Reverse of a str2ing is:", s[::-1])

print("Remove duplicate")

seen = set()
unique_str2 = ""
for x in s:
    if x not in seen:
        unique_str2 = unique_str2 + x
        seen.add(x)

print(unique_str2)

print("Check if two str2ings are anagrams")

#str21 = "listen"
str22 = "silent"
str21 = "silhgd"
    
def anagram(str21, str22):
    str21 = str21.replace(" ", "").lower()
    str22 = str22.replace(" ", "").lower()

    if sorted(str21) == sorted(str22):
        return "Anagram"
    else:
        return "Not a Anagram"
    
print(anagram(str21, str22))

print("Find the first non-repeating character")

repeating_str2 = "swiss"
repeating_str2 = repeating_str2.replace(" ", "").lower()
freq = Counter(repeating_str2)
for ch in repeating_str2:
    if freq[ch] ==1:
        print(ch)
print("Capitalize the first letter of each word")
capitalize = "hello world"

print(capitalize.title())

print("Check if str2ing contains only digits")
for x in "1234a56":
    if not x.isdigit():
        print("Not digit")

print("Count words in a str2ing")
countstr2ing = "Count words in a str2ing"
arrayofwords = countstr2ing.split()
print("Number of words:", len(arrayofwords))

print("Check if One str2ing is a Rotation of Another")

s1 = "HelloWorld"
s2 = "loWorldpil"
def Rotationstr2ing(s1, s2):
    if len(s1) != len(s2):
        return False
    return s2 in s1+s1

print(Rotationstr2ing(s1,s2))

print("Permutation of a str2ing")

def all_permutations(s):
    return [''.join(p) for p in permutations(s)] 
# join will join all the charaters in a tuple and for p in permuations means permutation will
#  give tuple of each permutations and join will join it so p is tuple

print(all_permutations("abcd"))

print("Compress a str2ing (Run Length Encoding)")

def Run_Length(s1):
    if not s1:
        return ""
    
    encoded = []
    count = 1
    
    for i in range(1, len(s1)):
        if s1[i] == s1[i - 1]:
            count += 1
        else:
            encoded.append(s1[i - 1] + str(count))  # ✅ convert count to str2ing
            count = 1

    encoded.append(s1[-1] + str(count))  # ✅ handle last group
    return ''.join(encoded)

print(Run_Length('aaabbbbbbbcc'))

print("Common largest prefix")

def PrefixLongest(s):
    if not s:
        return ""
    prefix = s[0]
    for s in s[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if prefix == "":
                return ""
    return prefix

strings = ["flower", "flow", "flight"]
print(PrefixLongest(strings))  # Output: "fl"

def findAnagrams(s, p):
        k = len(p)
        result = []
        strs = s[:k]
        left = 0
        
        for ch in range(k,len(s)):
            if ''.join(sorted(strs)) == ''.join(sorted(p)):
                result.append(left)
                
            left+=1
            strs = s[left:ch+1]
        return result
print(findAnagrams('abab', 'ab'))

def numSubarrayProductLessThanK(nums, k):
        prod = 1
        left = 0
        count = 0
        result = []
        while right < len(nums):
            prod*= nums[right]
            if prod < k:
                result.append(nums[left:right+1])
                right+=1
            else:
                left+=1
                right= left
                prod = 1
        return len(result)


print(numSubarrayProductLessThanK([10,5,2,6], 100))