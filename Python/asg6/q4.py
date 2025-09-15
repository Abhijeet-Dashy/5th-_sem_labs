tuple1 = (10, 2000)
tuple2 = (20, 4000)
tuple3 = (30, 5000)
result_dict = dict([tuple1, tuple2, tuple3])
print(result_dict)

t1 = (10, 23, 34, 40, 5)
res = tuple(reversed(t1))
for i in res:
    if i%2 == 0:
        print(i)

 
sales = [62000.00, 75000.00, 60000.00]
cost = [42500.00, 50000.00, 45500.00]
res = zip(sales, cost)
for i in res:
    print('profit:',i[0] - i[1])
print('total profit:',sum(sales) - sum(cost))

#Q7.


