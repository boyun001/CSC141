import random

# Three possible moves
choices = ["rock", "paper", "scissors"]

# Set scores for the user and the computer to 0 when beginning the game
user_score = 0
computer_score = 0

# Memory(AI): keep track of how many times the user has played each move
rock_count = 0
paper_count = 0
scissors_count = 0

print("=== Rock-Paper-Scissors (AI) ===")

# Ask the user to enter a number (prevents getting an error on letters)
rounds_text = input("How many rounds do you want to play? ")
while not rounds_text.isdigit():
    print("Please enter a number.")
    rounds_text = input("How many rounds do you want to play? ")
rounds = int(rounds_text)

# Counter for the current round
round_num = 1

# Game loop: runs every round
while round_num <= rounds:
    print("\n--- Round", round_num, "of", rounds, "---")

    # .lower() so "Rock" and "ROCK" also work
    user = input("rock, paper, or scissors? (q to quit): ").lower()

    # Quit the game when the user enters "q"
    if user == "q":
        break

    # For invalid input, ask again without using up a round
    if user != "rock" and user != "paper" and user != "scissors":
        print("Invalid input. Try again.")
        continue

    # AI function: counter the move the user plays most often
    if rock_count == 0 and paper_count == 0 and scissors_count == 0:
        # First round(no data yet), so pick randomly
        computer = random.choice(choices)
    elif rock_count >= paper_count and rock_count >= scissors_count:
        # User plays rock most -> computer plays paper (paper beats rock)
        computer = "paper"
    elif paper_count >= scissors_count:
        # User plays paper most -> computer plays scissors
        computer = "scissors"
    else:
        # User plays scissors most -> computer plays rock
        computer = "rock"

    # Keep track of the user's move for next rounds
    if user == "rock":
        rock_count = rock_count + 1
    elif user == "paper":
        paper_count = paper_count + 1
    else:
        scissors_count = scissors_count + 1

    print("Computer chose:", computer)

    # Announcing the result of the round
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
        # When the computer wins
        print("Computer wins!")
        computer_score = computer_score + 1

    # Move to the next round (only after a valid round)
    round_num = round_num + 1

# End of game and show results
print("\n=== Game Over ===")
print("Final score - You:", user_score, "Computer:", computer_score)
print("Your moves - rock:", rock_count, "paper:", paper_count, "scissors:", scissors_count)

if user_score > computer_score:
    print("You are the champion!")
elif computer_score > user_score:
    print("The computer wins this time!")
else:
    print("It's a draw!")
    