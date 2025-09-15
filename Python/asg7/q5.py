wlist = ['Cuttack', 'Bhubaneswar', 'Rourkela', 'Sambalpur']
sorted_list = sorted([(len(word), word) for word in wlist], key=lambda x: x[0])
print(sorted_list)
longest = max(sorted_list, key=lambda x: x[0])
print(f"Longest string: {longest[1]}")
print(f"Length of the longest string: {longest[0]}")
