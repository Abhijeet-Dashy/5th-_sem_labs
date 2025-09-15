a = int(input("Enter range:"))
f1, f2 = 0, 1
print("Fibonacci sequence:")
for i in range(a):
    print(f1, end=' ')
    f1, f2 = f2, f1 + f2
print()