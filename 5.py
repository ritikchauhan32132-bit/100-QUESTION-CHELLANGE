num = int(input("Enter 4 digit number: "))

reverse = 0
temp = num

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print("Reverse:", reverse)

if temp == reverse:
    print("Reverse is true")
else:
    print("Reverse is not true")