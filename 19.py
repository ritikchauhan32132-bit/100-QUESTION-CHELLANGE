# 19. Write a program that will take user input of (4 digits number) and 
# check whether the number is narcissist number or not. 

num = int(input("Enter 4 Digit Number: "))
sum = 0
orginal = num

while num > 0:
    digit = num % 10
    sum = sum + digit ** 4
    num = num // 10

if sum == orginal:
    print("This Number is Narcissist! ")
else:
    print("This Number is Not Narcissist! ")