# This is code written for Chapter 6, Activity 10

# (Use the isPrime Function) Listing 6.7,
# PrimeNumberFunction.py,
# provides the isPrime(number) function for testing
# whether a number is prime. Use this function to
# find the number of prime numbers less than 10,000.

def isprime(number):
    divisor = 2
    while divisor <= number / 2:
        if number % divisor == 0:
            return False
        divisor += 1
    return True

def printprimenumbers(numberofprimes):
    numberofprimesperline = 10
    count = 0
    number = 2

    while count < numberofprimes:
        if isprime(number):
            count += 1
            print(number, end=" ")
        if count % numberofprimesperline == 0:
            print()
        number += 1

def main():
    print("The first 50 prime numbers are")
    printprimenumbers(50)

main() 