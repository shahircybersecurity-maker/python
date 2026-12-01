bazar={
    "carrot":10.00,
    "coliflower":20.00,
    "tomato":10.00
}

cart = []
total = 0

for key, value in bazar.items():
    print(f"{key:10}:{value:.2f}")
    
while True:
    vagetable=input("Enter the vagetable item(q to Quit):").lower()
    if vagetable=="q":
     break
    elif bazar.get(vagetable) is not None:
       cart.append(vagetable)

for vagetable in cart:
   total += bazar[vagetable]
   print(vagetable, end=" ")
   
print()
print(f"total is:{total:.2f}")
   