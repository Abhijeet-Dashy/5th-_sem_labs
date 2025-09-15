def remove_duplicates(lst):
    unique_list = []
    for item in lst:
        if item not in unique_list:
            unique_list.append(item)
    return unique_list
l1 = [1, 2, 2, 3, 4, 4, 5, 1, 6]
print(l1)
result = remove_duplicates(l1)
print("List after removing duplicates:", result)