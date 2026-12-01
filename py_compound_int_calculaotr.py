price= 55
quantity= 4  
brand= 3

while True:
    price = float(input("Enter the price: "))
    if price < 0:
        print("Price must be higher than 0")
    else:
        break
      

while True :
    quantity = float(input("Enter the quantity: "))
    if quantity < 0:
        print("Quantity must be higher than 0")
    else:
        break
print(quantity)

while True:
    brand = int(input("Enter the brand: "))
    if brand < 0:
        print("Brand must be higher than 0")
    else:
        break
print(brand)

total = pow(price/ quantity, brand)
print(f"Total: {total:.2f}")       

print(price) 
print(quantity)
print(brand)      
print(total)

