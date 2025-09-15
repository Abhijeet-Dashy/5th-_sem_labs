def pali(lst) :
    return lst == lst[::-1]
l1=[]
n = int(input("Enter range of list:"))
for i in range(1,n+1) :
    a = int(input("Value :"))
    l1.append(a)
    
print("List :",l1)
print("is palindrome :",pali(l1))
