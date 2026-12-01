# if = Do some code only IF some condition is True
#Else do something else

                  ##statment##

response = input("are going to walk (y/n)")

if response == "":
    print("why you not responding!")
else:
    print(f"go home u lazy felloow {response}")    


response = input("are going to walk (yes/no)")

if response == "yes":
    print("lesss goooo")
else:
    print("go home u lazy felloow")    


age=int (input("Enter your age: "))

if age >= 100:
   print("You are too old to sign up")
elif age >= 18:
   print ("You are now signed up!")
elif age < 0:
    print ("You haven't been born yet!")
else:
    print ("You must be 18+ to sign up")



result=int(input("Enter your result score:"))

if  result>=65:
    print("you got higher than actual score! how!!!")
elif  result>=50:
    print("oh yes you have excellent result")
elif result<45:
    print("to pass you need more than this score")
else:
    print("but only few mark away still im fail!")           
     


