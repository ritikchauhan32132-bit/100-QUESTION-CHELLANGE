" 2. Write a program that will convert celsius value to fahrenheit  "

try:
    c = float(input("Enter Celsius: "))
    f = (c * 9/5) + 32
    print("Fahrenheit =", f)
except:
    print("Please Enter Vailed Number!")
    