def binary_search_recursive(lst, low, high, target): 
    if low <= high: 
        mid = (low + high) // 2 
        if lst[mid] == target: 
            return mid 
        elif lst[mid] > target: 
            return binary_search_recursive(lst, low, mid-1, target) 
        else: 
            return binary_search_recursive(lst, mid+1, high, target) 
    else: 
        return -1 
 
my_list = [10, 20, 30, 40, 50] 
x = int(input("Enter element to search: ")) 
res = binary_search_recursive(my_list, 0, len(my_list)-1, x) 
if res != -1: 
    print("Element found at index", res) 
else: 
    print("Element not found")