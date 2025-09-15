nums = list(map(int, input("Enter numbers separated by spaces: ").split()))

even_nums = []
odd_nums = []

for num in nums:
    if num % 2 == 0:
        even_nums.append(num)
    else:
        odd_nums.append(num)

even_sum = sum(even_nums)
odd_sum = sum(odd_nums)

print("Even numbers:", even_nums)
print("Sum of even numbers:", even_sum)
print("Odd numbers:", odd_nums)
print("Sum of odd numbers:", odd_sum)