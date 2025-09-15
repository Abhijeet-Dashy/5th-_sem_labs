T1 = (10, 23, 34, 40, 5)
reversed_tuple = tuple(reversed(T1))
print(reversed_tuple)
even_elements = [x for x in T1 if x % 2 == 0]
print(", ".join(map(str, even_elements)))

