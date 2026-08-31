# 12. Write a program to find the volume of the cylinder. Also find the 
# cost when ,when the cost of 1litre milk is 40Rs. 

r = float(input("Enter The Radius Of the Cylinder: "))
h = float(input("Enter The Height Of the Cylinder: "))

volume = (22/7) * r * r * h
liter = volume / 1000
cost = liter * 40

print(f"Cylinder Volume is: {volume} cm³")
print(f"In Cylender Milk Is: {liter} li")
print(f"Your all Milk Cost Is: {cost}$")
