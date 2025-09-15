def factors_sum(n): 
    factors = [] 
    for i in range(1, n+1): 
        if n % i == 0: 
            factors.append(i) 
    print("Factors:", factors) 
    return sum(factors) 

num = int(input("Enter a number: ")) 
print("Sum of factors:", factors_sum(num))