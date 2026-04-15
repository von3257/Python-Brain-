# This is code written for Chapter 6, Activity 18

# (Display matrix of 0s and 1s) Write a function that displays an n-by-n
# matrix using the following header:
# def printMatrix(n):
# Each element is 0 or 1, which is generated randomly. Write a test program that
# prompts the user to enter n and displays an n-by-n matrix.

import random

def printmatrix(n):
    for i in range(n):
        for j in range(n):
            print(random.randint(0,1), end=" ")
        print()
def main():
    n = int(input("Enter n: "))
    printmatrix(n)

main()