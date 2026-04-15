# This is code written for Chapter 2, Activity 19

# (Financial application: calculate future investment
# value) Write a program that reads in an
# investment amount, the annual interest
# rate, and the number of years, and displays
# the future investment value

investmentamount = eval(input("Enter the investment amount: "))
annualrate = eval(input("Enter the annual interest rate: "))
numberofyears = eval(input("Enter the number of years: "))

rateconversion = (annualrate / 100) / 12
yeartomonth = numberofyears * 12

futurevalue = investmentamount * (1 + rateconversion) ** yeartomonth

print(f"The accumulated value is {round(futurevalue,2)}")













