# This is code written for Chapter 10, Activity 12

import math

def gcd(numbers):
    result = numbers[0]
    for n in numbers [1:]:
        result = math.gcd(result, n)
    return result

def main():
    entries = input("Enter only five numbers: ")
    entries = [eval(x) for x in entries.split()]

    if len(entries) != 5:
        print("Error! Enter 5 numbers exactly.")
        return
    gcdentries = gcd(entries)
    print(f"The GCD is: {gcdentries}")

main()