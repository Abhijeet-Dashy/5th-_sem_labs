data = [42, 3.14, "hello", 2 + 3j, 7, "world", 0.5, 1+0j]

for i in data:
    if type(i) == int:
        print(f"{i} is of type int")
    elif type(i) == float:
        print(f"{i} is of type float")
    elif type(i) == complex:
        print(f"{i} is of type complex")
    elif type(i) == str:
        print(f'"{i}" is of type string')
    else:
        print(f"{i} is of unknown type")