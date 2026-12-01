canteen = {
   "tea" : 10,
    "samosa":12,
    "egg": 20,
    "paratha":15

}

total=0


for key, value in canteen.items():
    print(f"{key:10}:{value:.2f}")

while True:
    snacks=input("What do you want? (type done to finish)").lower()
    if snacks == "done":
        break
    elif canteen.get(snacks):
        program=int(input("how many?"))
        items = canteen[snacks] * program
        print(f"{program}x{snacks}={items}taka")
        total+=items
    else: 
        print("Sorry, we do not have that")
  

print((f"total is :{total:.2f}"))
       
        