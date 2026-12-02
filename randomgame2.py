import random

lowest_num=1
highest_num=100
answer=random.randint(lowest_num, highest_num)
guesses=0
is_runing=True

print("welcome to guess game")
print(f"please chooce num between: {lowest_num} & {highest_num}")

while is_runing:
    guess=input("Enter guess number:")

    if guess.isdigit():
        guess=int(guess)
        guesses+=1

        if guess < lowest_num or guess > highest_num:
            print("this is worong")
            print(f"please try again num between: {lowest_num} & {highest_num}")
        elif guess < answer:
            print("too low!try again")
        elif guess > answer:
            print("too high!try again")
        else:
            print("correct")
            print(f"total guesses:{guesses}")
            is_runing=False            
    else:
        print("invalid")
        print(f"please try again num between: {lowest_num} & {highest_num}")