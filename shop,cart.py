names=[]
marks=[]
total=0
while  True:
    name=input("Enter your name (q to quit):")
    if name=="q":
       break
    else:
        mark=float(input(f"student {name} enter your mark:"))
        names.append(name)
        marks.append(mark)
          
for name in names:
        print(name, end=" ")
for mark in marks:
        total+=mark
print()
print(f"students total score:{total}")


############################################




#names=[]
#marks=[]
#heighest_mark=0
#while True:
    #name=input("Enter your name(q to quit):")
    #if name.lower()=="q":
        #break
    #else:
        #mark=float(input(f"Student {name} enter your mark :"))
        #names.append(name)
        #marks.append(mark)
#print("--------students-mark---------")
#for i in range(len(names)):
    #print(names[i], marks[i])

#for mark in marks:
    #total += mark
    #if mark > highest:
        #highest = mark

#print(f"The total mark is {total}")
#print(f"The highest mark is {highest}")

#if len(marks) > 0:
    #print(f"The average mark is {total / len(marks)}")

    

#################################

#watchs=[]
#prices=[]
#total=0
#while True:
    #watch=input("Enter your watch name (q to quit) :")
    #if watch.lower()=="q":    
        #break
    #else:
        #price=float(input(f"Enter your price {watch}:"))
        #watchs.append(watch)
        #prices.append(price)
#print("--------your list__________")   

#for watch in watchs:
    #print(watch, end=" ")
#for price in prices:
    #total+=price
#print(f"so your price is {total}")       
