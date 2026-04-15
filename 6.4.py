# This is code written for Chapter 6, Activity 4

# Display an integer reversed) Write the following
# function to display an integer in reverse order:

def reverse(number):
    while number != 0:
        remainder = number % 10
        print(remainder, end = "")
        number = number // 10

def inorder():
    number = eval(input("Enter a number: "))
    print("Reverse: ", end = "")
    reverse(number)

inorder()