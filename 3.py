"  3. User will input (2numbers).Write a program to swap the numbers   "

a = int(input("Enter 1st Number: "))
b = int(input("Enter 2nd Number: "))

temp = a
a = b
b = temp

print(f"Value Of 1st is: {a}")
print(f"Value Of 2nd is: {b}")