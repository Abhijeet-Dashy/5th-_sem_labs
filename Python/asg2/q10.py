a = float(input("Enter value for a: "))
b = float(input("Enter value for b: "))
c = float(input("Enter value for c: "))
d = float(input("Enter value for d: "))
m = float(input("Enter value for m: "))
n = float(input("Enter value for n: "))
denominator = a * d - c * b
if denominator == 0:
    print("The equations do not have a unique solution (denominator is zero).")
else:
    x1 = (m * d - b * n) / denominator
    x2 = (n * a - m * c) / denominator
    print(f"x1 = {x1}")
    print(f"x2 = {x2}")