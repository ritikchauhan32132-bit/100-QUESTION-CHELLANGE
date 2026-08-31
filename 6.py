# 6. Write a program that will tell whether the 
# number entered by the user is odd or even. 

a = int(input("Enter a Number: "))
#  <-- check Odd or Even -->

if a > 0:
    if (a % 2 == 0):
        print("Even")
    else:
        print("Odd")
else:
    print("Please Enter Positive Number!")