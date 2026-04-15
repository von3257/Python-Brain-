# This is code written for Chapter 2, Activity 5

# (Financial application: calculate tips)
# Write a program that reads the subtotal and
# the gratuity rate and computes the gratuity and total.
# For example, if the user enters 10 for the subtotal
# and 15% for the gratuity rate, the program displays
# 1.5 as the gratuity and 11.5 as the total.

subtotal = eval(input("Enter your total bill: "))
gratuity = eval(input("Enter the gratuity rate in %: "))

gratuityconversion = gratuity / 100
gratuityamount = subtotal * gratuityconversion
totalbill = subtotal + gratuityamount

print(f"The gratuity of your bill is ${gratuityamount},"
f" bringing you to a total of ${totalbill}.")