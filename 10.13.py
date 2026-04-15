# This is code written for Chapter 10, Activity 13

def eliminateduplicates(lst):
    newlist = []
    for numbers in lst:
        if numbers not in newlist:
            newlist.append(numbers)
    return newlist

def main():
    numbers = input("Enter 10 numbers with one space in between: ")
    numbers = [eval(x) for x in numbers.split()]

    distinct = eliminateduplicates(numbers)

    print(f"The distinct numbers are: {distinct}")

main()
