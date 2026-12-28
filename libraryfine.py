library={
    "story"      : 2 ,
     "science"    : 3 ,
     "comic"      : 1 ,
      "math"      : 4 
}
count=0
total=0

for key, value in library.items():

    print(f"{key:10}:{value:.2f}")

while True:

    seller=input("Which book kind? (type done to finish)").lower()

    if seller=="done":

        break

    elif library.get(seller):

        selleragain=int(input("How many days late?:"))

        equation=library[seller]*selleragain

        print(f"{seller} x {selleragain} = {equation}")

        count+=1

        total+=equation

    else:
         
         print("Sorry, we do not have that kind.")  

print(f"count:{count}")

print(f"total:{total}")         