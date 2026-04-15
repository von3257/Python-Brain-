# This is code written for Chapter 6, Activity 48

def format(number, width):
    number = str(number)
    if len(number) >= width:
        return number
    else:
        return "0" * (width - len(number)) + number

number = eval(input("Enter an integer: "))
width = eval(input("Enter the width: "))
print("The formatted number is", format(number,width))
