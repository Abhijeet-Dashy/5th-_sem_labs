def insert_element(lst, pos, elem): 
    lst.insert(pos, elem) 
    return lst 
my_list = [1, 2, 3, 4, 5] 
a = int(input("Enter pos :"))
b = int(input("Enter num :"))
print("Updated List:", insert_element(my_list, a, b))