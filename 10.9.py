# This is code written for Chapter 10, Activity 9

import math
def mean(numbers):
    return sum(numbers) / len(numbers)

def deviation(numbers):
    m = mean(numbers)
    return math.sqrt(sum((x - m) ** 2 for x in numbers) / (len(numbers) - 1))

def main():
    numbers = [eval(x) for x in input("Enter numbers with one space in between: ").split()]
    meanvalue = mean(numbers)
    deviationvalue = deviation(numbers)
    print("The mean is", round(meanvalue, 2))
    print("The standard deviation is", round(deviationvalue, 2))

main()
