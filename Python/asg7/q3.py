s = input("Enter a string:")
short_form = ''.join([word[0].upper() for word in s.split()])
print(short_form)
