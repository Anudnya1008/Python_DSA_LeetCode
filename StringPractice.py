from itertools import permutations
from typing import Counter


print("Is the string Palindrome")

pali = "madam7"
if pali == pali[::-1]:
    print("Yes it is a palindrome")
else:
    print("No it is not a palindrome")

print("Remove duplicate")
dup_str = "abacbacde"
seen = set()
uni_string = ''
for item in dup_str:
    if item not in seen:
        seen.add(item)
        uni_string = uni_string + item
print(uni_string)

s1 = "listen"
s2 = "silent"
s1 = s1.replace(" ", "").upper()
s2 = s2.replace(" ", "").upper()
if sorted(s1)== sorted(s2):
    print(f"Strings {s1} and {s2} are anagrams")
else:
    print(f"Strings {s1} and {s2} are not anagrams")

pali = pali.replace(" ", "").lower()
freq = Counter(pali)
for ch in pali:
    if freq[ch] == 1:
        print("1st unique letter is", ch)
        break
print("Check if string contains only digits")
str1 = "123"
print(str1.isdigit())

str2 = "Hello how are you my friend?"
words = str2.split()
print("Count of words:", len(words))

print("Check if One string is a Rotation of Another")
str3 = "HelloWorld"
str4 = "loWorldHel"
str3 = str3.replace(" ", "").lower()
str4 = str4.replace(" ", "").lower()
if len(s1) == len(s2):
    print(str4 in str3+str3)

print("Permutation of a string")
prem_str = "abc"
prems = ["".join(p) for p in permutations(prem_str)]
print(prems)

print("Common largest prefix")
strings = ["flower", "flow", "flight"]
