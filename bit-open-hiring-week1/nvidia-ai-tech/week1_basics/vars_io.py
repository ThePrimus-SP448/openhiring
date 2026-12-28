name = input("enter your name: ")
age = int(input("enter age: "))
branch = input("branch: ")

print("name is", name)
print("age:", age)
print("branch: " + branch)

a = int(input("first number: "))
b = int(input("second number: "))
s = a + b
diff = a - b
mul = a * b
print("sum =", s)
print("diff =", diff)
print("product =", mul)
if b != 0:
    print("div =", a / b)
else:
    print("cannot divide by zero")

cgpa = float(input("enter cgpa: "))
print(f"{name} from {branch} has {cgpa} cgpa")
temp_c = float(input("temp in celsius: "))
f = (temp_c * 9 / 5) + 32
print("fahrenheit:", f)
