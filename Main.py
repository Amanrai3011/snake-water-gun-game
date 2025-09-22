# Snake Water Gun Game
# In this project, the computer and the user compete against each other 
# by choosing Snake, Water, or Gun. 
# Rules:
#   1 for Snake
#  -1 for Water
#   0 for Gun
#
# Game rules:
#   • Snake drinks Water → Snake wins
#   • Gun shoots Snake → Gun wins
#   • Water douses Gun → Water wins
#   • Same choices → Draw

import random

# Computer randomly selects one choice: Snake(1), Water(-1), or Gun(0)
computer = random.choice([-1, 0, 1])

# Taking user input: 's' for Snake, 'w' for Water, 'g' for Gun
youstr = input("Enter your choice: ")

# Dictionary to convert user input into numeric values
youDict = {"s": 1, "w": -1, "g": 0}

# Dictionary to convert numeric values back to readable strings
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

# Convert the user's string input (s/w/g) into corresponding numeric value
you = youDict[youstr]

# Print both player's choices in human-readable form
print(f"You chose  {reverseDict[you]}\n Computer chose {reverseDict[computer]}")

# Check the result of the game
if (computer == you):
    # If both choices are the same → it's a draw
    print("Its a draw")

else:
    # All possible win/lose conditions
    if(computer == -1 and you == 1):
        # Snake(1) vs Water(-1) → Snake wins
        print("You win!")
    elif(computer == -1  and you == 0):
        # Water(-1) vs Gun(0) → Water wins → Computer wins
        print("You loose!")
    elif(computer == 1  and you == -1):
        # Snake(1) vs Water(-1) → Snake wins → Computer wins
        print("You loose!")
    elif(computer == 1  and you == 0):
        # Snake(1) vs Gun(0) → Gun wins → You win
        print("You Win!")
    elif(computer == 0  and you == -1):
        # Gun(0) vs Water(-1) → Water wins → You win
        print("You Win!")
    elif(computer == 0  and you == 1):
        # Gun(0) vs Snake(1) → Gun wins → Computer wins
        print("You loose!")
    else:
        # Just in case something unexpected happens
        print("something went wrong!")
