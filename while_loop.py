# while loop = execute some code WHILE some condition remains true

client=int(input(" Please enter the number of car you have: "))
while client < 1 or client > 5:
    print(" You have entered an invalid number of cars. Please try again.")
    client=int(input(" Please enter the number of car you have: "))
print(" You have entered a valid number of cars. You may proceed with your purchase.")


car=input(" Do you want to buy car (y/n): ") 
while not car =="y":
    print(" You have chosen not to buy a car. Please try again.")
    car=input(" Do you want to buy car (y/n): ")
print(" You have chosen to buy a car. Please proceed with your purchase.")    



cash=int(input(" Please enter the amount of cash you have: "))
while cash < 100: 
    print(" You do not have enough cash. Please try again.")
    cash=int(input(" Please enter the amount of cash you have: "))
print(" You have enough cash. You may proceed with your purchase.")  




username=(input(" Please enter your username: "))
while username != "tabibmuttakirshahir":
    print(" You are not the admin. Please try again.")
    username=(input(" Please enter your username: "))
print(" You are the admin. Welcome back, tabibmuttakirshahir!")