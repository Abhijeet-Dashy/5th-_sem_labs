def shift_list(lst):
    if not lst:
        return lst
    return [lst[-1]] + lst[:-1]

my_list = [1, 2, 3, 4, 5]
shifted = shift_list(my_list)
print("Original list:", my_list)
print("Shifted list:", shifted)