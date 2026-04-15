# This is code written for Chapter 4, Activity 4

import random

number1 = random.randint(0,99)
number2 = random.randint(0,99)

print(f"What is the sum of {number1} + {number2}?")
answer = int(input("Answer: "))

if answer == (number1 + number2):
    print("True!")
else:
    print("False!")

