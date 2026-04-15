# This is code written for Chapter 4, Activity 17

import random

gamechoice = ["scissors", "paper", "rock"]
gameindex = {"scissors": 0, "rock": 1, "paper": 2}

computer = random.randint(0,2)

userchoice = int(input("Select scissors (0), paper (1), rock (2): "))

print(f"The computer is {gamechoice[computer]}. You are {gamechoice[userchoice]}.")

# draw
if userchoice == computer:
    print("It is a draw!")

# user choice wins
elif userchoice == 0 and computer == 2:
    print("You lost!")

elif userchoice == 1 and computer == 0:
    print("You lost!")

elif userchoice == 2 and computer == 1:
    print("You lost!")

# user choice loses
else:
    print("You won!")

