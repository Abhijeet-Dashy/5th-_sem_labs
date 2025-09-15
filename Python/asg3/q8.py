a = int(input("Enter val: "))
count = 0
for i in range(1,a+1):
    if a % i == 0 :
        count += 1
        
if count == 2: 
    print("is prime",a)