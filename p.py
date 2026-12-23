pharmacy={
    "saline": 22,
    "napa": 33,
    "flexo":44,
    "sergel": 55
}

total=0
for key, value in pharmacy.items():
    print(f"{key:10}:{value:.2f}")
    
while  True:
    seller=input("what you want?(type q for quit )").lower()

    if seller=="q":
        break

    elif pharmacy.get(seller):
        selleragain=int(input("How many?:"))
        equation=pharmacy[seller]*selleragain
        print(f"{seller}x{selleragain}={equation}")
        total+=equation

    else:
        print("sorry we dont have the product")

print(f"the bill total:{total}")                