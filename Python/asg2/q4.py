import math
x = int(input("Enter the coordinates of x :"))
y = int(input("Enter the coordinates of y :"))
x1 = int(input("Enter the coordinates of x1 :"))
y1 = int(input("Enter the coordinates of y1 :"))

dis =  math.sqrt((x1 - x)**2 + (y1 - y)**2)
print(f"Distance from origin to point (x, y) is: {dis}")
