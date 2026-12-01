shop={
    "pen": 5 ,
    "pencil": 3 ,
    "khata": 40 ,
    "eraser": 4 
}

Total=0

for key, value in shop.items():
    print(f"{key}:{value}")
while True:
    shopkeeper=input("What do you want? (type done to finish):").lower()
    if shopkeeper == "done" :
        break
    elif shop.get(shopkeeper): 
        product=int(input("how many?:"))
        line_total = shop[shopkeeper] * product
        print(f"{shopkeeper} x {product} = {line_total} taka")
        Total += line_total
    else:
       print("sorry we dont have that")  

if Total > 100:
    discount = Total * 0.10
    print(f"Discount: {discount:.2f} taka")
    print(f"You pay: {Total - discount:.2f} taka")
print(f"Total bill: {Total:.2f} taka")