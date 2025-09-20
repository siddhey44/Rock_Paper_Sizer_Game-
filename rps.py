import random

def play_game(rounds):
    choices = {"R": "Rock", "P": "Paper", "S": "Scissors"}
    score_user = 0
    score_computer = 0

    for i in range(1, rounds + 1):
        print(f"\nRound {i}:")

        # User input
        user_choice = input("Enter R for Rock, P for Paper, S for Scissors: ").upper()
        if user_choice not in choices:
            print("Invalid choice! Please enter R, P, or S.")
            continue  # skip to next round

        # Computer choice
        computer_choice = random.choice(list(choices.keys()))

        print(f"You chose {choices[user_choice]}, Computer chose {choices[computer_choice]}.")

        # Determine winner
        if user_choice == computer_choice:
            print("It's a Tie!")
        elif (user_choice == "R" and computer_choice == "S") or \
             (user_choice == "P" and computer_choice == "R") or \
             (user_choice == "S" and computer_choice == "P"):
            print("You Win this round! 🎉")
            score_user += 1
        else:
            print("Computer Wins this round! 🤖")
            score_computer += 1

        # Show current score
        print(f"Score => You: {score_user} | Computer: {score_computer}")

    # Final results
    print("\nFinal Results:")
    if score_user > score_computer:
        print(f"You Won the Game! Final Score: You {score_user} - {score_computer} Computer 🎊")
    elif score_computer > score_user:
        print(f"Computer Won the Game! Final Score: Computer {score_computer} - {score_user} You 🤖")
    else:
        print(f"It's a Tie Game! Final Score: {score_user} - {score_computer}")


# Main execution
try:
    total_rounds = int(input("Enter number of rounds you want to play: "))
    play_game(total_rounds)
except ValueError:
    print("Invalid input! Please enter a number.")
