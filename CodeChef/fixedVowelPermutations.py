# cook your dish here
from math import factorial 
s=input()
consonants=0
for ch in s:
    if ch not in "AEIOU":
        consonants+=1
ans = factorial(consonants)
print(ans)
