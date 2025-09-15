def linear_search(lst, target): 
    for i in range(len(lst)): 
        if lst[i] == target: 
            return i 
    return -1 
 
my_list = [10, 20, 30, 40, 50] 
x = int(input("Enter element to search: ")) 
res = linear_search(my_list, x) 
if res != -1: 
    print("Element found at index", res) 
else: 
    print("Element not found") 