option = {
    "pencil": 20,
    "eraser": 15,
    "notebook": 25,
    "marker": 30
}

cart = []
total_price = 0.0

print("Available items:")
print("----------------")
for item, price in option.items():
    print(f"{item:10}: ${price}")
print("----------------")

while True:
    user = input(f"Enter your item you want (q to quit): "  ).lower()
   

    if user == "q":
        print("Exiting the program.")
        break

    if user in option:
        cart.append(user)
        total_price += option[user]
        print(f"{user:10} added to cart. Total price: ${total_price:.2f}")

    else:
        print("Item not available. Please choose a valid item name.")

    if len(cart) >= 3:
        print("You have reached the maximum number of items in your cart.") 

print("-----------------")
print("Your cart contains:", cart)
print(f"Total price: ${total_price:.2f}")
print("Thank you for shopping with us!") 
print("-----------------")     
