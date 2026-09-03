# 17. Write a program that will take three digits from the user and add 
# the square of each digit. 

num1 = int(input("Enter 1st Number: "))
num2 = int(input("Enter 2nd Number: "))
num3 = int(input("Enter 3rd Number: "))

if num1 and num2 and num3 > 0:
	sq1 = num1 * num1
	sq2 = num2 * num2
	sq3 = num3 * num3

	print(f"Squre 1st Number: {sq1}")
	print(f"Squre 2nd Number: {sq2}")
	print(f"Squre 3rd Number: {sq3}")

	add1 = sq1 + sq2 + sq3

	print(f"All Squre Are Total Is: {add1}")