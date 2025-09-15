n = int(input("Enter the number of elements: "))
lst = []
for i in range(n):
    elem = int(input(f"Enter element {i+1}: "))
    lst.append(elem)
print("The created list is:", lst)