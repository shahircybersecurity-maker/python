import random

lowest_num=1
highest_num=100
answer=random.randint(lowest_num, highest_num)
guesses=0
is_running=True

print("welcome to random game")
print(f"please choice from {lowest_num} & {highest_num}")

while is_running:
    guess=input("Enter your guess:")
    
    if guess.isdigit():
        guess=int(guess)
        guesses+=1

        if guess < lowest_num or guess > highest_num:
            print("This not valid ")
            print(f"please choice from {lowest_num} & {highest_num}")
        elif guess < answer:
            print("too low! try again")
        elif guess > answer:
            print("too high! try again")  
        else:
            print("correct")
            print(f"Total guesses:{guesses}") 
            is_running=False         

    else:
        ("invalid")
        print(f"please try again and choice between {lowest_num} to {highest_num}")    