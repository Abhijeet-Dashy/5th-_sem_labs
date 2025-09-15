# Q7: Separate numbers and letters from a string
string = "India played 5 matches, won 3, lost 1, and draw 1."
letters = []
numbers = []
for word in string.split():
    if word.isdigit():
        numbers.append(word)
    elif any(char.isdigit() for char in word):
        for char in word:
            if char.isdigit():
                numbers.append(char)
            else:
                letters.append(char)
    else:
        letters.append(word)
print("Letters:", letters)
print("Numbers:", numbers)
