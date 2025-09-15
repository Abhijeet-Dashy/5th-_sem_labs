
my_list = []
n = int(input("How many elements do you want to add? "))
for i in range(n):
    elem = input(f"Enter element {i+1}: ")
    my_list.append(elem)

print("Current List:", my_list)
search_elem = input("Enter the element to search: ")

if search_elem in my_list:
    new_elem = input("Enter the new element to update: ")
    index = my_list.index(search_elem)
    my_list[index] = new_elem
    print("Element updated.")
else:
    print("Element not found.")

print("Updated List:", my_list)