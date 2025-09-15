def power(base, exp): 
    if exp == 0: 
        return 1 
    return base * power(base, exp - 1) 
 
x = int(input("Enter base: ")) 
y = int(input("Enter exponent: ")) 
print("Result:", power(x, y))