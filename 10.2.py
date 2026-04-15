# This is code written for Chapter 10, Activity 2
# (Reverse the numbers entered) Write a program that reads a list
# of integers and displays them in the reverse order in which
# they were read.

def main():
    numbers = (input("Enter some integers with space in between: "))
    items = numbers.split()
    numbers = [eval(x) for x in items]
    numbers.reverse()
    print(numbers)

main()