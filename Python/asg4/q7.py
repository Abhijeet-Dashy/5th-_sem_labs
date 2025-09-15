def binary_search(lst, target): 
    low, high = 0, len(lst) - 1 
    while low <= high: 
        mid = (low + high) // 2 
        if lst[mid] == target: 
            return mid 
        elif lst[mid] < target: 
            low = mid + 1 
        else: 
            high = mid - 1 
    return -1 
 
my_list = [10, 20, 30, 40, 50] 
x = int(input("Enter element to search: ")) 
res = binary_search(my_list, x) 
if res != -1: 
    print("Element found at index", res) 
else: 
    print("Element not found") 