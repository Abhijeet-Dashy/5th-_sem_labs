a = int(input("Enter range :"))

for i in range(1,a+1) :
    count = 0
    for j in range(1,i+1):
        if i % j == 0 :
            count += 1
    if count == 2: 
        print("is prime",i)