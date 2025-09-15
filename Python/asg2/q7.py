amt = int(input("Enter bal:"))
g = input("Gender (M/F) :")
s = input("senior citizen or not (1/0):")
if amt >= 5000:
    amt += amt * 0.05
    if g.upper() == 'F' and 10000 <= amt <= 50000 and s == '1':
        amt += amt * 0.05
        
else:
    if s == '0':
        amt -= amt * 0.02

print(f"New amt : {amt}")
