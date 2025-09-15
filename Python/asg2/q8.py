a = int(input("Enter mark1 :"))
b = int(input("Enter mark2 :"))
c = int(input("Enter mark3 :"))
sum = a+b+c
avg = sum/3
if avg >= 90 and avg <= 100:
    print("O")
elif avg >= 80 and avg <= 90:
    print("E")
elif avg >= 70 and avg <= 80:
    print("A")
elif avg >= 60 and avg <= 70:
    print("B")
elif avg >= 50 and avg <= 60:
    print("C")
else :
    print("F")
