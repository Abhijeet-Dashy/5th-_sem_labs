a = int(input("Enter range:"))
def is_armstrong(num):
    temp = num
    power = 0
    while temp > 0:
        power += 1
        temp //= 10
    temp = num
    result = 0
    while temp > 0:
        digit = temp % 10
        result += digit ** power
        temp //= 10
    return num == result

print("Armstrong numbers in range 1 to", a, "are:")
for i in range(1, a + 1):
    if is_armstrong(i): print(i)
