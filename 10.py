# 10. Write a program that will take user input of cost price and selling 
# price and determines whether its a loss or a profit

cost_price = float(input("Enter Cost Price: "))
selling_price = float(input("Enter Selling Price: "))

loss = cost_price - selling_price
profit = selling_price - cost_price

if cost_price > selling_price:
    print(f"You are loss in {loss}$")
elif cost_price < selling_price:
    print(f"You are profit in {profit}$")
else:
    print("Your Profit Equles To Your Cost!")