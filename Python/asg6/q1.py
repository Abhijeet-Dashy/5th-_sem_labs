list1 = [10, 20, 30, 40]
list2 = [11, 21, 31, 41]
for item1, item2 in zip(list1, reversed(list2)):
    print(item1, item2)
