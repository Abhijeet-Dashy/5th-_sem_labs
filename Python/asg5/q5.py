list1 = ['a', 'b', 'c', 'd']
list2 = ['1', '2', '3', '4']
result = []

i = 0
while i < len(list1) and i < len(list2):
    result.append(str(list1[i]) + str(list2[i]))
    i += 1

print("Concatenated list:", result)