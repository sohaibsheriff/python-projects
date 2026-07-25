import random
computer_choice = random.choice(["rock", "paper", "scissor"])
print("This game is Rock,Paper,Scissors! Try your best!")
player_choice = str(input("Enter your choice:").lower())
if player_choice == computer_choice:
 print("No points for anyone!")
elif player_choice == "rock" and computer_choice == "paper":
 print(f"Computer wins! Computer chose {computer_choice}")
elif player_choice == "paper" and computer_choice == "rock":
 print(f"player wins! Computer chose {computer_choice}")
elif player_choice == "paper" and computer_choice == "scissor":
 print(f"Computer wins! Computer chose {computer_choice}")
elif player_choice == "scissor" and computer_choice == "paper":
 print(f"Player wins! Computer chose {computer_choice}")
elif player_choice == "rock" and computer_choice == "scissor":
 print(f"Player wins! Computer chose {computer_choice}")
elif player_choice == "scissor" and computer_choice == "rock":
 print(f"Computer wins! Computer chose {computer_choice}")