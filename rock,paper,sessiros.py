import random

options=("rock", "paper" , "scissors")
runing=True

while runing:
    
   player=None
   computer=random.choice(options)

   while player not in options:
    player=input("Enter your choice (rock,paper,scissors):").lower()

   print(f"player:{player}")
   print(f"computer:{computer}")

   if player==computer:
         print("It's a tie!")

   elif player== "paper" and computer== "rock":
         print("You win")

   elif player == "scissors" and computer == "paper":
         print("You win")

   elif player == "rock"  and computer == "scissors":
         print("You win")

   else:
         print("<<<<<<You lose>>>>>")            

   if not input("PLAY AGAIN (Y/N):").lower() == "y":
        runing=False

print("Thanks For Playing")        