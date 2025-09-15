# lst1 = ['india', 'usa', 'uk', 'canada']
# lst2 = ['delhi', 'washington', 'london', 'ottawa']
# lst3 = zip(lst1, lst2)
# print(lst3)
# print(list(lst3))


roll = [1,2,3,4]
marks= [89, 78, 90, 67]
res = zip(roll, marks)
print(dict(res))

l1 = ['man', 'wo', 'mon']
l2 = ['go','man','day']
r = [i+j for i,j in zip(l1, l2)]
print(r)

pairs = [(1,'a'), (2,'b'), (3,'c')]
nums, chars = zip(*pairs)
print(nums)
print(chars)

# emp = {101:{'name':'abc', 'age':23},
#        102:{'name':'xyz', 'age':25}}

# for i in emp:
#     for j in emp[i]:
#         print(j, ":", emp[i][j])

emp = {'jack':101, 'jill':102}
a = input("Enter the value:")
print(emp.get(a, "Not found"))   