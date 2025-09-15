def add_sub(a, b): 
    return a + b, a - b 
x = int(input("Enter first number: ")) 
y = int(input("Enter second number: ")) 
add, sub = add_sub(x, y) 
print("Addition:", add) 
print("Subtraction:", sub) 