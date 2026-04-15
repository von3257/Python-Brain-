# This is code written for Chapter 3, Activity 11

number = int(input("Enter an integer: "))

reversed = 0
while number > 0:
    reversed = reversed * 10 + number % 10
    number = number // 10

print(f"The reversed number is {reversed}")