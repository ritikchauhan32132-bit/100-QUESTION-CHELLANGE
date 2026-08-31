# 9. Write a program that take a user inputr of three angles and will 
# find out whether it can form a triangle or not. 

a1 = float(input("Enter 1st Angle: "))
a2 = float(input("Enter 2nd Angle: "))
a3 = float(input("Enter 3rd Angle: "))

if( a1 + a2+ a3 == 180.00 ):
    print("This is a trangle!")
else:
    print("This is not a trangle!")