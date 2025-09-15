units = int(input("Enter number of units consumed: "))

if units <= 200:
    amount = units
elif units <= 300:
    amount = 200 + (units - 200) * 2
else:
    amount = 200 + 200 + (units - 300) * 3.5

if amount < 100:
    amount = 100

surcharge = 0
if amount > 600:
    surcharge = amount * 0.15
    amount += surcharge

print("Units Consumed:", units)
print("Meter Charge: 100")
print("Surcharge:", surcharge)
print("Total Amount:", amount)
