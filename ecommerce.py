print("Greetings! Welcome to our ecommerce shop")
name = input("please enter your name:")
qty = int(input("please enter the quantity of items you want to purchase:"))
price = float(input("please enter the price of the item:"))
total = qty * price
print(f"Hello {name}, the total cost for {qty} items at ${price} each is ${total:}. Thank you for shopping with us!")