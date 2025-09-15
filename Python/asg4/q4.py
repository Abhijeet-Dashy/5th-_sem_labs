def gross_salary(basic, bonus=10000): 
    da = 0.6 * basic 
    hra = 0.2 * basic 
    gross = basic + da + hra + bonus 
    return gross 
basic_pay = float(input("Enter basic pay: ")) 
print("Gross Salary:", gross_salary(basic_pay)) 