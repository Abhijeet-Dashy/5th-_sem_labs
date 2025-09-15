data = [2,3,4,44,5,6,32,55]
even,odd = 0,0
for i in data :
    if i%2 == 0: 
        even += i
    else:
        odd += i
        
print("sum of even :",even)
print("sum of odd :",odd)

    