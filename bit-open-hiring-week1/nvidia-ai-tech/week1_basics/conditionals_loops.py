print("1. even or odd")
n = int(input("enter a number: "))
if n % 2 == 0:
    print("even")
else:
    print("odd")

print()
print("2. grade checker")
m = int(input("enter marks out of 100: "))
if m >= 90:
    print("grade A")
elif m >= 75:
    print("grade B")
elif m >= 60:
    print("grade C")
elif m >= 40:
    print("grade D")
else:
    print("fail")

print()
print("3. sum of n numbers")
num = int(input("enter n: "))
total = 0
i = 1
while i <= num:
    total = total + i
    i = i + 1
print("sum is", total)

print()
print("4. star pattern")
rows = int(input("how many rows: "))
for r in range(1, rows + 1):
    print("*" * r)

print()
print("5. multiplication table")
t = int(input("table of: "))
for j in range(1, 11):
    print(t, "x", j, "=", t * j)
