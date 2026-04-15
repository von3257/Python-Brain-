# This is code written for Chapter 10, Activity 10

def main():
    numbers = input("Enter numbers with a space in between: ")
    items = numbers.split()
    numbers = [eval(x) for x in items]
    reverse(numbers)
    print(numbers)

def reverse(order):
    for i in range(len(order) // 2):
        order[i], order[len(order) - i - 1] = order[len(order) - i - 1], order[i]

    return order
main()
