input_str = "rose,lily,lotus,rose,jasmine,lily"
print(input_str)
words = input_str.split(',')
unique = sorted(set(words), reverse=True)
print(','.join(unique))
