from typing import Counter


person = {
    "name": "Anu",
    "age": 29,
    "number": 876543222
}
person["hobby"] = "Music"
person["interest"] = "Dance"
print("________0____________")

print(person["hobby"])
print("________1____________")

person["age"] = 28
print(person["age"])
print("_______Loop__________")
for s in person.values():
    print(s)

del person["interest"]
print("_________2___________")
print("name" in person)
print("__________4__________")
values = person.values()
print(values)
print("_______List__________")
values = list(person.values())
print(values)

print("_____Key-Value_______")

for key, value in person.items():
    print(f"{key}: {value}")
print("_____Key_______")
print(person.keys())
print("_____Value_______")
print(person.values())

numbers = {1,2,3,4}
print("Set:", numbers)
numbers.add(6)
print("Set after insertion:", numbers)
numbers.pop()
print("Set after pop:", numbers)
numbers.remove(3)
print("Set after delete:", numbers)

for x in numbers:
    print(x)
print("Set lookup", 5 in numbers)
print("Set lookup", 2 in numbers)


#---------Problems----------

print("---------Problems----------")
print("frequency of word")
words = ["cat", "dog", "cat", "mouse", "dog"]

def FrequencyOfWord(words):
   freq = {}
   for word in words:
       freq[word] = freq.get(word, 0)+1
   print(freq)


FrequencyOfWord(words)
print("Count Frequency of Elements")
def FrequencyofElemnt(nums):
    freq ={}
    for num in nums:
        freq[num] = freq.get(num, 0)+1
    print(freq)

FrequencyofElemnt([1,2,2,3,3,4,3,4,2,1,4])

print("Check for Duplicates")
def DuplicateNums(nums):
    freq ={}
    for num in nums:
        freq[num] = freq.get(num, 0)+1
        if freq[num] > 1:
            return True
    return False
print(DuplicateNums([1,2,3,4]))

print("Find First Non-Repeating Character")

def NonRepeatingChar(s):
    repeating_str2 = s.replace(" ", "").lower()
    seen = Counter(repeating_str2)
    value = []
    for ch in repeating_str2:
        if seen[ch] == 1:
            value.append(ch)
    print(value[0])

NonRepeatingChar("s wissiar")

print("Two Sum")








