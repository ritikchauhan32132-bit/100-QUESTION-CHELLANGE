"   1. User will input (3ages).Find the oldest one    "


a = int(input("Enter 1 Number: "))
b = int(input("Enter 2 Number: "))
c = int(input("Enter 3 Number: "))

try:
    if a > b and a > c:
        print("A is older than B or C ! :", a)
    elif b > a and b > c:
        print("B is older than A or C ! :", b)
    elif c > a and c > b:
        print("C is older than A or B ! :",c)
    else:
        print("All Numbers Are Same! : ",c)
except:
    print("Please Enter Vailed Number!")