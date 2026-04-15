# This is code written for Chapter 3, Activity 7

# (Random character) Write a program that displays
# a random uppercase letter using the time.time() function.

import time

currenttime = time.time()

timeinteger = int(currenttime)
alphabet = timeinteger % 26

letter = chr(65 + alphabet)

print(letter)