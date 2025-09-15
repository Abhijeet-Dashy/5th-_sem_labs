list1 = []
n = int(input("Enter range of list:"))
for i in range(1,n+1) :
    a = int(input("Value :"))
    list1.append(a)
min_val = min(list1)
max_val = max(list1)

print(f"Min: {min_val}, Max: {max_val}")
list2 = []
m = int(input("Enter range of list:"))
for i in range(1,n+1) :
    a = int(input("Value :"))
    list2.append(a)

print("Values in range:")
for val in list2:
    if min_val <= val <= max_val:
        print(val)