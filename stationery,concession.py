stationery={
   "pencil":5.0,
   "pen" : 10.0,
   "notebook": 30.0
}
cart=[]
total=0
product=0

for key, value in stationery.items():
   print(f"{key:10}:${value:.2f}")

while True:
   shop=input("Enter your item (q - quit):").lower()  
   if shop == "q":
        break 
   elif stationery.get(shop)is not None:
       cart.append(shop)
       
for shop in cart:
        total+=stationery[shop]
        print(shop, end=" ")

product=len(cart)
print(f"Products selected: {product}")
print(f"total is:${total:.2f}")    