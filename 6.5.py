# This is code written for Chapter 6, Activity 5

# (Sort three numbers) Write the following
# function to display three numbers in
# increasing order:

def displaysorted(num1, num2, num3):

    numbers = [num1, num2, num3]

    numbers.sort()
    print(numbers[0], numbers[1], numbers[2])

def main():
    n1 = eval(input("Enter the first number: "))
    n2 = eval(input("Enter the second number: "))
    n3 = eval(input("Enter the third number: "))

    print("Numbers Sorted: ",end = "")
    displaysorted(n1,n2,n3)

main()