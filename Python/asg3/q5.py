l = []
while 1:
    a = int(input("Enter:"))
    if(a==0):
        break
    l.append(a)
    
sum = 0
for i in l :
    sum += i

avg = sum / len(l)

print("Sum :",sum)
print("avg :",avg)
