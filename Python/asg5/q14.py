m = int(input("Enter number of rows (m): "))
n = int(input("Enter number of columns (n): "))

matrix = []

print("Enter the elements row-wise:")

for i in range(m):
    row = []
    for j in range(n):
        val = int(input(f"Element [{i+1}][{j+1}]: "))
        row.append(val)
    matrix.append(row)

print("\nThe matrix is:")
for row in matrix:
    print(' '.join(str(x) for x in row))