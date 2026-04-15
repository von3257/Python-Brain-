#6.18
import random

def printmtrx(n):
    for i in range(n):
        for j in range(n):
            print(random.randint(0,1), end=" ")
        print()
def main():
    n = int(input("Enter n: "))
    printmtrx(n)

main()