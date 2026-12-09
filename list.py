option = {
    "pencil": 20,
    "eraser": 15,
    "notebook": 25,
    "marker": 30
}
available_items = "\n".join(
    f"{key:10}: ${value}" for key, value in option.items()
)
cart = []
total_price = 0.0
runing = True
while runing:

 while True:
    user = input(
        f"Available items:\n{available_items}\n"
        "Enter your item (q to quit): "
    ).lower()

    if user == "q":
        print("Exiting the program.")
        break

    if user in option:
        cart.append(user)
        total_price += option[user]
        print(f"{user} added to cart. Total price: ${total_price:.2f}")

    else:
        print("Item not available. Please choose a valid item name.")

    if len(cart) >= 5:
        print("You have reached the maximum number of items in your cart.") 
        runing = False

print("Your cart contains:", cart)
print(f"Total price: ${total_price:.2f}")
print("Thank you for shopping with us!")      
