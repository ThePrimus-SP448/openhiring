first = input("first name: ")
last = input("last name: ")
roll = input("roll no: ")
print("student:", first + " " + last)
print("roll:", roll)

x = int(input("x: "))
y = int(input("y: "))
print("before swap:", x, y)
temp = x
x = y
y = temp
print("after swap:", x, y)

rad = float(input("radius: "))
area = 3.14 * rad * rad
print("area of circle is", area)

sec = int(input("enter seconds: "))
mins = sec // 60
rem = sec % 60
print(mins, "min", rem, "sec")

city = input("city: ")
print("from", city.upper(), "- length:", len(city))
