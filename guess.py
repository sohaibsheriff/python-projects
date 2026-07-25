import random

print("Welcome to the guess game where you have to guess between 1 and 300!")

player = input("What is your name, Player 1? ")
number = random.randint(1, 300)

guess = int(input("Enter your choice: "))

while guess != number:
    if guess > number:
        print("Too high!")
    else:
        print("Too low!")

    guess = int(input("Enter your choice: "))

print(f"Congratulations, {player}, you are correct!")