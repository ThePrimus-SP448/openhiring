print("ex 1 - largest of three")
a = int(input("num 1: "))
b = int(input("num 2: "))
c = int(input("num 3: "))
if a >= b and a >= c:
    print("largest is", a)
elif b >= a and b >= c:
    print("largest is", b)
else:
    print("largest is", c)

print()
print("ex 2 - reverse string")
s = input("enter word: ")
rev = ""
for ch in s:
    rev = ch + rev
print("reversed:", rev)

print()
print("ex 3 - factorial")
n = int(input("enter n: "))
fact = 1
for i in range(1, n + 1):
    fact = fact * i
print("factorial:", fact)

print()
print("ex 4 - vowel count")
txt = input("enter text: ")
cnt = 0
for letter in txt:
    if letter in "aeiouAEIOU":
        cnt = cnt + 1
print("vowels:", cnt)

print()
print("ex 5 - prime check")
p = int(input("enter number: "))
if p <= 1:
    print("not prime")
else:
    flag = 0
    for k in range(2, p):
        if p % k == 0:
            flag = 1
            break
    if flag == 0:
        print("prime")
    else:
        print("not prime")
