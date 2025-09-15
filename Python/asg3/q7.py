a = int(input("Enter val:"))
b = int(input("Enter another val:"))
def gcd(x, y):
    while y:
        x, y = y, x % y
    return x

print("GCD is:", gcd(a, b))