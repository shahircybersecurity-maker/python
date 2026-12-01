pharmacy={
    
    "paracetamol": 10 ,
    "bandage"    : 15 ,
    "syrup"     : 80 ,
    "plaster"    : 5 
}

itemsold=0
total=0

for key, value in pharmacy.items():
    print(f"{key:10}:{value:.2f}")
while True:
    seller=input("Which item? (type done to finish)").lower()
    if seller=="done":
       break
    elif pharmacy.get(seller):
        selleragain=int(input("How many?:"))
        if selleragain > 10:   # বদল ২: elif-এর ভেতরে নতুন if                   
         print("Sorry, maximum 10 per item.")
        else:    # বদল ৩: বাকি সব কাজ else-এর ভেতরে
         equation=pharmacy[seller]*selleragain
         print(f"{seller}x{selleragain}={equation}") 
         itemsold+=1
         total+=equation    
    else:
        print("Sorry, we do not have that item.") 
print(f"iteamsold:{itemsold}")
print(f"total:{total}")             