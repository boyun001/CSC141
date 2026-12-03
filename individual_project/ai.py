import random

choices = ["rock", "paper", "scissors"]
user_score = 0
computer_score = 0

rock_count = 0
paper_count = 0
scissors_count = 0

print("=== Rock-Paper-Scissors (AI) ===")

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

    # AI: counter the move the user plays most often
    if rock_count == 0 and paper_count == 0 and scissors_count == 0:
        computer = random.choice(choices)
    elif rock_count >= paper_count and rock_count >= scissors_count:
        computer = "paper"
    elif paper_count >= scissors_count:
        computer = "scissors"
    else:
        computer = "rock"

    # remember the user's move for next time
    if user == "rock":
        rock_count = rock_count + 1
    elif user == "paper":
        paper_count = paper_count + 1
    else:
        scissors_count = scissors_count + 1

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
print("Your moves - rock:", rock_count, "paper:", paper_count, "scissors:", scissors_count)

if user_score > computer_score:
    print("You are the champion!")
elif computer_score > user_score:
    print("The computer wins this time!")
else:
    print("It's a draw!")