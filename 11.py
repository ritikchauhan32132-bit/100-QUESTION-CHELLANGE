# 11. Write a program to find the simple interest when the value of 
# principle,rate of interest and time period is given. 

#  P x R x T /100 = SI

P = int(input("Enter Princple of Money: "))
R = int(input("Enter Rate of Money: "))
T = int(input("Enter Time Duration of Money: "))

paisa = ( P * T * R)/100
print(f"Your Total Interest Is : {paisa} $")