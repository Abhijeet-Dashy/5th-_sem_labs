string1 = "10, 20, 30, 40"
string2 = "Raj, Vipul, Kajal, alpana"
keys = string1.split(',')
values = string2.split(',')
dictionary = dict(zip(keys, values))
print(dictionary)
