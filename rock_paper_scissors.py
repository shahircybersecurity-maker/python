import random

options = ["rock", "paper", "scissors"]
running = True


while running:
    player_choice = None
    computer_choice = random.choice(options)

    

    while player_choice not in options:
        player_choice = input("Enter your choice (rock, paper, scissors):").lower()

    print(f"You chose: {player_choice}")
    print(f"Computer chose: {computer_choice}")
    

    if player_choice == computer_choice:
            print("It's a tie!")

    elif player_choice == "rock" and computer_choice == "scissors":
            print("You win! Rock beats scissors.")

    elif player_choice == "paper" and computer_choice == "rock":
            print("You win! Paper beats rock.")

    elif player_choice == "scissors" and computer_choice == "paper":
            print("You win! Scissors beats paper.")

    else:
            print("You lose! Better luck next time.")
            
    if input("Do you want to play again? (y/n): ").lower() != "y":
            running = False

print("Thanks for playing!")                