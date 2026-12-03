import random

choices = ["rock", "paper", "scissors"]
user_score = 0
computer_score = 0

print("=== Rock-Paper-Scissors ===")

rounds = int(input("How many rounds do you want to play? "))
round_num = 1

while round_num <= rounds:
    print("\n--- Round", round_num, "of", rounds, "---")
    user = input("rock, paper, or scissors? (q to quit): ")

    if user == "q":
        break

    if user != "rock" and user != "paper" and user != "scissors":
        print("Invalid input. Try again.")
        continue

    computer = random.choice(choices)
    print("Computer chose:", computer)

    if user == computer:
        print("Tie!")
    elif user == "rock" and computer == "scissors":
        print("You win!")
        user_score = user_score + 1
    elif user == "paper" and computer == "rock":
        print("You win!")
        user_score = user_score + 1
    elif user == "scissors" and computer == "paper":
        print("You win!")
        user_score = user_score + 1
    else:
        print("Computer wins!")
        computer_score = computer_score + 1

    round_num = round_num + 1

print("\n=== Game Over ===")
print("Final score - You:", user_score, "Computer:", computer_score)

if user_score > computer_score:
    print("You are the champion!")
elif computer_score > user_score:
    print("The computer wins this time!")
else:
    print("It's a draw!")