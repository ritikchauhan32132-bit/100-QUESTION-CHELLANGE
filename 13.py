# 13. Write  a program that will tell whether the given
# number is divisible by 3 & 6

a = int(input("Enter a Number: "))

if(a % 3 == 0 and a % 6 == 0):
    print("This Number is Divisible for 3 and 6!")
else:
    print("This Number is not Divisible for 3 and 6!")